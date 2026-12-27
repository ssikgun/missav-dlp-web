"""DLCDN-001. Run on CT108 in an exclusive maintenance window."""
import hashlib, json, os, pathlib, shutil, subprocess, time, tempfile, shlex
P = pathlib.Path
name = 'missav-dlp-web'
old = 'sha256:a8d2337c2a20e10c439d281122640eeb6c0c00a67536e777a5d9925c310dfe18'
src = 'a75aa0824ca32761181e0f47b14db983a63be659'
files = ['app.py','teddy_playlist_fetch.py']
before = ['b1a88b0dff00d77c5d83208a3abf4f988ee4f199a1325444f3185225cd948889','24338c9df43ced451bbf3b4c691b2ae8cf9c20bc70d79b877a2a569dc04e01c7']
after = ['e1b4235362c7bf14a6b4b7d0e5243a704bf273a462b58b9dda3cde8b2631c161','dced919f5cd820ac9b3dbd0d3711c1d717469f5f0d374217f7ee71dcad964e76']
def require(ok,msg):
    if not ok: raise SystemExit('STOP '+msg)
def out(*a):
    return subprocess.check_output(a,text=True).strip()
def inspect(n):
    return json.loads(out('docker','inspect',n))[0]
def idle():
    return out('docker','exec',name,'python','-B','-c',"""
import pathlib,json,hashlib
p=pathlib.Path('/downloads')
b=(p/'.tasks.json').read_bytes()
d=json.loads(b)
rows=list(d.values()) if isinstance(d,dict) else d
assert len(rows)==1 and rows[0].get('error_kind')=='playlist_blocked' and rows[0]['status'].startswith('에러')
assert not list((p/'.teddy-mp4-queue').glob('*.json'))
print(hashlib.sha256(b).hexdigest())
""")
def check_live():
    c=inspect(name)
    require(c['Id']==live['Id'] and c['State']['Running'] and c['Image']==old,'container changed')
    rows=out('docker','top',name,'-eo','pid,nlwp,comm').splitlines()[1:]
    require(sorted(x.split()[1:] for x in rows)==[['8','python'],['8','spoofdpi']],'process/thread change')
    require([l.split()[0] for l in out('docker','exec',name,'sha256sum',*['/app/'+f for f in files]).splitlines()]==before,'source mismatch')
    require(not any(x.strip() in ('docker-buildx','buildctl','ffmpeg','buildkitd') for x in out('ps','-eo','comm=').splitlines()),'builder/remux active')
    require(idle()==snapshot,'queue changed')
def parity(a,b):
    for k in ('Env','User','Entrypoint','Cmd','WorkingDir'):
        x,y=a['Config'][k],b['Config'][k]
        require((sorted(x or [])==sorted(y or [])) if k=='Env' else x==y,'config '+k)
    for k in ('PortBindings','GroupAdd','RestartPolicy','NetworkMode','Privileged','CapAdd','Devices'):
        require(a['HostConfig'].get(k)==b['HostConfig'].get(k),'host '+k)
    def mounts(c):
        return sorted((m['Destination'],m['Source'],m['RW']) for m in c['Mounts'])
    require(mounts(a)==mounts(b),'mounts')
def health(image):
    for _ in range(20):
        if inspect(name)['Image']==image and subprocess.run(['curl','-s','--max-time','2','-o','/dev/null','-w','%{http_code}','http://127.0.0.1:58000/'],capture_output=True).stdout in (b'302',b'200'):
            return True
        time.sleep(1)
    return False
repo=P(__file__).resolve().parent.parent
os.umask(0o077)
require(out('hostname','-s')=='downloader' and os.geteuid()==0,'host')
live=inspect(name)
labels=live['Config']['Labels']
key='com.docker.compose.'
root=P(labels[key+'project.working_dir'])
require(root==P('/opt/missav-dlp-web') and labels[key+'service']==name,'project')
require(not any(m['Destination'] in ['/app','/app/app.py','/app/teddy_playlist_fetch.py'] for m in live['Mounts']),'code mounted')
base=live['Config']['Image']
require(inspect(base)['Id']==old,'rollback tag')
snapshot=idle()
check_live()
stamp=time.strftime('%Y%m%d-%H%M%S')
backup=root/'backups'/'dlcdn001'/stamp
backup.mkdir(parents=True)
print('BACKUP',backup,flush=True)
def compose_inputs(container):
    groups=container['HostConfig'].get('GroupAdd') or []
    require(len(groups)==1 and str(groups[0]).isdecimal(),'ambiguous Writer group')
    origin=[x.partition('=')[2] for x in container['Config']['Env'] if x.startswith('TEDDY_PUBLIC_ORIGIN=')]
    require(len(origin)==1 and origin[0].strip(),'missing live public origin')
    return {'TEDDY_LIBRARY_DELETE_DISCOVERY_WRITER_GID':str(groups[0]),'TEDDY_PUBLIC_ORIGIN':origin[0]}
inputs=compose_inputs(live)
envfile=root/'gluetun.env'
require(envfile.is_file(),'missing gluetun.env')
os.environ.update(inputs)
compose=['docker','compose','--env-file',str(envfile),'-p',labels[key+'project'],'--project-directory',str(root)]
for p in labels[key+'project.config_files'].split(','):
    require(P(p).is_file(),'compose file missing')
    compose+=['-f',p]
os.chdir(root)
def model(cmd): return json.loads(out(*cmd,'config','--format','json'))
initial=model(compose)
service=initial['services'][name]
require([str(g) for g in service.get('group_add',[])]==[inputs['TEDDY_LIBRARY_DELETE_DISCOVERY_WRITER_GID']],'writer group drift')
require(service.get('environment',{}).get('TEDDY_PUBLIC_ORIGIN')==inputs['TEDDY_PUBLIC_ORIGIN'],'origin drift')
require(service['image']==base and inspect(service['image'])['Id']==old,'compose image drift')
env=dict(x.split('=',1) for x in live['Config']['Env'])
require(all(env.get(k)==v for k,v in service.get('environment',{}).items()),'environment drift')
tag=name+':dlcdn001-'+stamp
override=backup/'image.json'
override.write_text(json.dumps({'services':{name:{'image':tag}}}))
nextcmd=compose+['-f',str(override)]
candidate=model(nextcmd)
candidate['services'][name]['image']=service['image']
require(initial==candidate,'compose drift')
up=['up','-d','--no-deps','--no-build','--pull','never','--force-recreate',name]
(backup/'rollback.sh').write_text('set -eu\ncd '+shlex.quote(str(root))+'\n'+''.join('export '+k+'='+shlex.quote(v)+chr(10) for k,v in inputs.items())+shlex.join(compose+up)+'\n')
(backup/'original.json').write_text(json.dumps(live))
ctx=backup/'context'
ctx.mkdir()
for f,digest in zip(files,after):
    data=subprocess.check_output(['git','-C',str(repo),'show',src+':'+f])
    require(hashlib.sha256(data).hexdigest()==digest,'candidate mismatch')
    (ctx/f).write_bytes(data)
    (ctx/f).chmod(0o644)
(ctx/'Dockerfile').write_text('FROM '+base+'\nCOPY app.py teddy_playlist_fetch.py /app/\n')
disk=out('docker','info','--format','{{.DockerRootDir}}')
require(shutil.disk_usage(disk).free>17*1024**3,'space')
require(int(P('/proc/meminfo').read_text().split('MemAvailable:')[1].split()[0])>3*1024**2,'RAM')
time.sleep(16)
check_live()
print('Stopped-build recovery after verifying builder exit and space: docker start '+live['Id'],flush=True)
subprocess.run(['docker','stop','-t','60',live['Id']],check=True)
require(not inspect(name)['State']['Running'] and inspect(base)['Id']==old,'stop/base')
with (backup/'build.log').open('w') as log:
    proc=subprocess.Popen(['docker','build','--network=none','--pull=false','-t',tag,str(ctx)],stdout=log,stderr=subprocess.STDOUT)
    low=False
    while proc.poll() is None:
        low |= shutil.disk_usage(disk).free<5*1024**3
        time.sleep(.3)
require(proc.returncode==0 and not low and shutil.disk_usage(disk).free>5*1024**3,'inspect build.log and free space before restart')
image=inspect(tag)
layers=inspect(old)['RootFS']['Layers']
require(image['RootFS']['Layers'][:-1]==layers and inspect(base)['Id']==old,'base layers')
require([x.split()[0] for x in out('docker','run','--rm','--network=none','--entrypoint','sha256sum',tag,*['/app/'+f for f in files]).splitlines()]==after,'image hash')
subprocess.run(['docker','run','--rm','--network=none','--entrypoint','python',tag,'-B','-c','import ast,pathlib,teddy_playlist_fetch; ast.parse(pathlib.Path("/app/app.py").read_text())'],check=True)
require(model(compose)==initial,'compose changed')
print('BUILD PASS. Rollback: bash',backup/'rollback.sh',flush=True)
try:
    subprocess.run(nextcmd+up,check=True)
    require(health(image['Id']),'HTTP')
    parity(live,inspect(name))
    idle()
except BaseException:
    print('DEPLOY FAILED. Restoring original image.',flush=True)
    subprocess.run(compose+up,check=True)
    require(health(old),'rollback health')
    print('ROLLBACK PASS')
    raise
print('DEPLOY PASS',image['Id'],'REAL_DOWNLOAD NOT_TESTED')
