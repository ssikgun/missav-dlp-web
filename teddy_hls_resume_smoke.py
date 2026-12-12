"""Fake (no network) checks for safe HLS resume. Usage: python -I teddy_hls_resume_smoke.py <repo or /app copy with downloader_runtime_overlay/>"""
import ast, importlib.util, json, os, pathlib, sys, tempfile, threading, queue
from contextlib import contextmanager
from types import SimpleNamespace as NS

ROOT = pathlib.Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location('safety', ROOT / 'downloader_runtime_overlay/teddy_download_safety.py')
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)

V = 'https://cdn.fixture.invalid/abc/720p/video.m3u8?v=AAA'

def pl(tok, n=4, path='seg', extra_tag=None, key_tok=None, durations=None):
    lines = ['#EXTM3U', '#EXT-X-VERSION:3', '#EXT-X-TARGETDURATION:4']
    if key_tok:
        lines.append(f'#EXT-X-KEY:METHOD=AES-128,URI="key.bin?v={key_tok}"')
    if extra_tag:
        lines.append(extra_tag)
    for i in range(n):
        d = durations[i] if durations else '4.0'
        lines += [f'#EXTINF:{d},', f'{path}{i}.ts?v={tok}&n={tok}{i}']
    lines.append('#EXT-X-ENDLIST')
    return '\n'.join(lines) + '\n'

def prep(d, text, variant=V, saved=0, with_playlist=True, task='t1'):
    sp = lambda i: os.path.join(d, f'{i:05d}.ts')
    h, segs = s.hls_playlist_identity(variant, text)
    fl = ''.join(f"file '{sp(i)}'\n" for i in range(len(segs)))
    kw = dict(variant_url=variant, playlist_text=text) if with_playlist else {}
    m, reused = s.prepare_hls_resume(d, task, h, len(segs), fl, sp, **kw)
    for i in range(saved):
        pathlib.Path(sp(i)).write_bytes(b'piece-%d' % i * (i + 3))
        s.record_hls_segment(d, task, h, i, sp(i))
    return h, sorted(reused)

def snapshot_ts(d):
    return {n: pathlib.Path(d, n).read_bytes() for n in sorted(os.listdir(d)) if n.endswith('.ts')}

fails = 0
def check(name, cond, info=''):
    global fails
    print(('PASS' if cond else 'FAIL'), name, ('' if cond else info))
    fails += 0 if cond else 1

def scenario(old, new, saved=2, new_variant=V, old_variant=V, with_playlist_first=True):
    d = tempfile.mkdtemp(prefix='resume-fix-')
    prep(d, old, variant=old_variant, saved=saved, with_playlist=with_playlist_first)
    before = snapshot_ts(d)
    try:
        h2, reused = prep(d, new, variant=new_variant)
        m = json.load(open(os.path.join(d, 'resume-plan.json')))
        return dict(ok=True, reused=reused, bound=m['plan_sha256'] == h2, d=d, before=before)
    except s.DownloadSafetyError as e:
        return dict(ok=False, err=str(e), d=d, before=before, after=snapshot_ts(d))

# 1 unchanged playlist resumes as before
r = scenario(pl('AAA'), pl('AAA'))
check('1 같은 목록 -> 받은 조각 2개 이어 씀', r['ok'] and r['reused'] == [0, 1], r)

# 2 first run saves a playlist copy and a query-free plan copy
d = tempfile.mkdtemp(prefix='resume-fix-')
prep(d, pl('AAA'))
names = set(os.listdir(d))
first = pathlib.Path(d, 'resume-playlist-first.m3u8').read_text() if 'resume-playlist-first.m3u8' in names else ''
src = json.load(open(os.path.join(d, 'resume-plan-source.json'))) if 'resume-plan-source.json' in names else {}
man = json.load(open(os.path.join(d, 'resume-plan.json')))
check('2 처음 받을 때 목록 사본 저장', first == pl('AAA') and src.get('entries') and man.get('plan_fingerprint')
      and not any('?' in e[1] for e in src['entries']), names)

# 3 token-only change (unknown query key) resumes, reuses verified pieces, rebinds the plan
r = scenario(pl('AAA'), pl('BBB'))
check('3 주소 뒤쪽 값(토큰)만 바뀜 -> 조각 재사용', r['ok'] and r['reused'] == [0, 1] and r['bound'], r)
# 3b and pieces recorded after the rebind still verify on the next resume
if r['ok']:
    h_b, _ = s.hls_playlist_identity(V, pl('BBB'))
    p2 = os.path.join(r['d'], '00002.ts'); pathlib.Path(p2).write_bytes(b'third')
    s.record_hls_segment(r['d'], 't1', h_b, 2, p2)
    _, reused = prep(r['d'], pl('CCC'))
    check('3b 바뀐 뒤 받은 조각도 다음 재개 때 재사용', reused == [0, 1, 2], reused)

# 4 key link and variant link token changes resume too
r = scenario(pl('AAA', key_tok='K1'), pl('BBB', key_tok='K2'),
             new_variant='https://cdn.fixture.invalid/abc/720p/video.m3u8?v=ZZZ')
check('4 키/목록 주소 토큰만 바뀜 -> 조각 재사용', r['ok'] and r['reused'] == [0, 1], r)

# 5 changed segment paths stop, pieces kept, Korean note says what changed
r = scenario(pl('AAA'), pl('BBB', path='other'))
check('5 조각 주소 경로가 바뀜 -> 멈추고 조각 보존, 이유 표시',
      not r['ok'] and r['before'] == r['after'] and '조각 주소 경로 4곳' in r['err'] and 'http' not in r['err'], r)

# 6 changed count stops with a note naming the count change
r = scenario(pl('AAA'), pl('AAA', n=5))
check('6 조각 수가 바뀜 -> 멈추고 "조각 수 4개 -> 5개"',
      not r['ok'] and r['before'] == r['after'] and '조각 수 4개 -> 5개' in r['err'], r)

# 7 changed durations stop
r = scenario(pl('AAA'), pl('BBB', durations=['4.0', '4.0', '3.5', '4.0']))
check('7 조각 길이가 바뀜 -> 멈추고 "조각 길이 1곳(처음 3번째 조각)"',
      not r['ok'] and r['before'] == r['after'] and '조각 길이 1곳(처음 3번째 조각)' in r['err'], r)

# 8 changed tag stops with the tag named
r = scenario(pl('AAA'), pl('BBB', extra_tag='#EXT-X-DISCONTINUITY-SEQUENCE:1'))
check('8 태그가 바뀜 -> 멈추고 태그 이름 표시',
      not r['ok'] and 'EXT-X-DISCONTINUITY-SEQUENCE' in r['err'], r)

# 9 different quality variant stops
r = scenario(pl('AAA'), pl('BBB'), new_variant='https://cdn.fixture.invalid/abc/480p/video.m3u8?v=AAA')
check('9 다른 화질 목록 -> 멈춤', not r['ok'] and '경로(화질 등)' in r['err'], r)

# 10 refused playlist is kept next to the pieces for diagnosis
check('10 거부된 목록 사본 보관', os.path.isfile(os.path.join(r['d'], 'resume-playlist-rejected.m3u8')))

# 11 old manifest (made before this fix, no fingerprint) with saved pieces still stops (cannot prove)
r = scenario(pl('AAA'), pl('BBB'), with_playlist_first=False)
check('11 예전 방식 기록 + 조각 있음 -> 증명 못 하니 멈춤(오늘과 동일)',
      not r['ok'] and r['before'] == r['after'] and '비교할 수 없음' in r['err'], r)

# 12 today's case: nothing saved yet (first segment refused), playlist differs on retry -> resume starts fresh
for label, first_with in (('새 방식', True), ('예전 방식', False)):
    r = scenario(pl('AAA'), pl('BBB', path='other', n=6), saved=0, with_playlist_first=first_with)
    filelist = pathlib.Path(r['d'], 'filelist.txt').read_text() if r['ok'] else ''
    check(f'12 받은 조각 0개 + 목록이 크게 바뀜({label}) -> 막히지 않고 새 목록으로 시작',
          r['ok'] and r['reused'] == [] and r['bound'] and filelist.count('file ') == 6, r)

# 13 a half-written piece counts as saved media: no silent restart
d = tempfile.mkdtemp(prefix='resume-fix-')
prep(d, pl('AAA'))
pathlib.Path(d, '00000.ts.1.2.tmp').write_bytes(b'half')
try:
    prep(d, pl('BBB', path='other')); check('13 반쯤 쓴 조각 있으면 멈춤', False)
except s.DownloadSafetyError:
    check('13 반쯤 쓴 조각 있으면 멈춤', True)

# 14 a piece changed on disk is still refused after a token-only rebind attempt
r = scenario(pl('AAA'), pl('AAA'))
pathlib.Path(r['d'], '00001.ts').write_bytes(b'tampered!!')
try:
    prep(r['d'], pl('BBB')); check('14 디스크의 조각 내용이 바뀌면 멈춤', False)
except s.DownloadSafetyError as e:
    man = json.load(open(os.path.join(r['d'], 'resume-plan.json')))
    h_a, _ = s.hls_playlist_identity(V, pl('AAA'))
    check('14 디스크의 조각 내용이 바뀌면 멈춤(기록도 그대로)', 'SHA' in str(e) and man['plan_sha256'] == h_a, str(e))

# 15 callers that do not pass the playlist keep the old strict behaviour
d = tempfile.mkdtemp(prefix='resume-fix-')
prep(d, pl('AAA'), with_playlist=False)
h_b, segs = s.hls_playlist_identity(V, pl('BBB'))
sp = lambda i: os.path.join(d, f'{i:05d}.ts')
try:
    s.prepare_hls_resume(d, 't1', h_b, 4, ''.join(f"file '{sp(i)}'\n" for i in range(4)), sp)
    check('15 목록을 안 넘기는 호출은 예전처럼 엄격', False)
except s.DownloadSafetyError:
    check('15 목록을 안 넘기는 호출은 예전처럼 엄격', True)

# 16 the real download function passes the playlist through (end to end, fake network):
#    fresh task, first segment refused (403) -> stop; retry gets a re-signed playlist ->
#    the run reaches the segment step again and stops on the same 403, not on the resume guard.
E = {'teddy_download_safety': s, '__builtins__': __builtins__}
import hashlib, re, time, shutil
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
E.update(dict(os=os, time=time, threading=threading, json=json, re=re, hashlib=hashlib, shutil=shutil,
              ThreadPoolExecutor=ThreadPoolExecutor, FIRST_COMPLETED=FIRST_COMPLETED, wait=wait))
tree = ast.parse((ROOT / 'teddy_entrypoint.py').read_text())
names = ['_check_task_state', '_interruptible_sleep', '_fetch_segment', '_fetch_variant_playlist', '_download_hls_resumable']
tree.body = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names]
exec(compile(tree, 'teddy_entrypoint.py', 'exec'), E)

class Storage:
    def __init__(self, *a, **k): pass
    def __enter__(self): return self
    def __exit__(self, *exc): return False
    def consume_written(self, n): pass
s.StorageWriteTransaction = Storage
s.ensure_download_start_space = lambda *a: None
class Cancelled(Exception): pass
class Paused(Exception): pass

def run_task(root, playlist_text, variant):
    calls = []
    def fetch_variant(*a, **k):
        calls.append('variant'); return NS(status_code=200, text=playlist_text, content=b'')
    def fetch_segment(*a, **k):
        calls.append('segment'); return NS(status_code=403, text='', content=b'')
    tasks = {'fx': {'status': '다운로드 중', 'network_mode': 'vpn'}}
    core = NS(tasks=tasks, DOWNLOAD_DIR=root, settings={}, DownloadCancelled=Cancelled,
              IMPERSONATE_TARGETS=('a',), cffi_requests=NS(get=fetch_variant), CROSS_SITE_HEADERS={},
              save_tasks=lambda: None)
    h = NS(get=fetch_segment, invalidate=lambda *a: None, workers_from_settings=lambda *a: 1,
           write_mode_from_settings=lambda *a: 'parts', transport_mode_for_task=lambda *a: 'per-worker',
           pool_clients_from_settings=lambda *a: 1, http_version_from_settings=lambda *a: 'auto')
    E.update(dict(core=core, SEGMENT_RETRY_ATTEMPTS=3, PLAYLIST_RETRY_ATTEMPTS=1, SEGMENT_RETRY_BACKOFF=(0, 0, 0),
                  PLAYLIST_RETRY_BACKOFF=(0,), SEGMENT_TIMEOUT_SECONDS=2, DownloadPaused=Paused, teddy_hls_transport=h))
    try:
        E['_download_hls_resumable']('fx', variant, {}, os.path.join(root, 'out.mp4'))
        return 'finished', calls
    except s.HLSRequestRefused as e:
        return 'refused-403', calls
    except s.DownloadSafetyError as e:
        return 'guard: ' + str(e), calls
    except Exception as e:
        return f'other {type(e).__name__}: {e}', calls

root = tempfile.mkdtemp(prefix='resume-fix-e2e-')
first = run_task(root, pl('AAA'), V)
second = run_task(root, pl('BBB'), 'https://cdn.fixture.invalid/abc/720p/video.m3u8?v=ZZZ')
third = run_task(root, pl('CCC', path='other', n=6), V)
check('16 첫 조각 403 -> 재시도해도 이어받기 경고로 막히지 않고, 같은 403에서 정직하게 멈춤',
      first[0] == 'refused-403' and second[0] == 'refused-403' and third[0] == 'refused-403'
      and first[1].count('segment') == 1 and second[1].count('segment') == 1,
      (first, second, third))

print('FAILS', fails)
sys.exit(1 if fails else 0)
