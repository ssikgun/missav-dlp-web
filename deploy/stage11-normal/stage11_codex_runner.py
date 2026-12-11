#!/usr/bin/env python3
"""Text-only, bounded Unix-socket supervisor for the CT108 Codex CLI identity."""
from __future__ import annotations
import base64, grp, hashlib, ipaddress, json, os, re, select, signal, socket, socketserver, struct, sys, uuid
import subprocess, tempfile, threading, time
from pathlib import Path

SOCKET = Path("/run/stage11-codex/runner.sock")
STATE = Path("/var/lib/stage11-codex")
WORK = STATE / "work"
CODEX = "/usr/local/bin/codex"
MODEL = "gpt-6-luna"
EFFORT = "medium"
TOOLS_DISABLED = (
    "shell_tool", "view_image", "apps", "code_mode_host", "code_mode",
    "code_mode_only", "image_generation", "plugins", "remote_plugin",
    "multi_agent", "multi_agent_v2",
)
VERSION = 1
SUPPORTED_TIMEOUT_SECONDS = (30, 120)
MAX_FRAME = 256_000
MAX_PROMPT = 128_000
MAX_RESULT = 8 * 1024 * 1024
MAX_EVENTS = 4 * 1024 * 1024
BUSY = threading.BoundedSemaphore(1)
TRIAL_USER = "s11-codex-trial"
TRIAL_HOME = Path("/var/lib/s11-codex-trial")
TRIAL_CODEX = "/opt/s11-codex-trial/bin/codex"
HOSTS = {"auth.openai.com", "chatgpt.com", "api.openai.com"}
PROTECTED = (
    "/opt/missav-dlp-web", "/opt/missav-pwa-subtitle-stage11",
    "/opt/missav-pwa-subtitle-stage11-boundary", "/mnt", "/media", "/run/docker.sock",
)
ID_RE = re.compile(r"^[A-Za-z0-9._:-]{1,160}$")
STAGE_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,79}$")


def pipe(a,b):
    for s in (a,b): s.settimeout(12)
    while True:
        ready,_,_=select.select([a,b],[],[],25)
        if not ready: return
        for s in ready:
            data=s.recv(65536)
            if not data: return
            (b if s is a else a).sendall(data)
class Proxy(socketserver.BaseRequestHandler):
    def handle(self):
        c=self.request
        c.settimeout(8)
        try:
            hdr=b''
            while not hdr.endswith(b'\r\n\r\n') and len(hdr)<8192:
                ch=c.recv(1)
                if not ch: return
                hdr+=ch
            fields=hdr.split(b'\r\n',1)[0].decode('ascii').split()
            if len(fields)!=3 or fields[0]!='CONNECT' or fields[1] not in {h+':443' for h in HOSTS}:
                c.sendall(b'HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n'); return
            host=fields[1].split(':')[0]
            for fam,kind,proto,_,addr in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM):
                if not ipaddress.ip_address(addr[0]).is_global: continue
                with socket.socket(fam,kind,proto) as upstream:
                    try:
                        upstream.settimeout(8); upstream.connect(addr)
                    except OSError: continue
                    c.sendall(b'HTTP/1.1 200 Connection Established\r\n\r\n')
                    pipe(c,upstream)
                    return
            c.sendall(b'HTTP/1.1 502 Bad Gateway\r\nContent-Length: 0\r\n\r\n')
        except (OSError,ValueError): return
class Relay(socketserver.BaseRequestHandler):
    def handle(self):
        try:
            with socket.socket(socket.AF_UNIX) as x:
                x.connect(self.server.unix_path)
                pipe(self.request,x)
        except OSError: return


def receive_exact(sock, count):
    data = bytearray()
    while len(data) < count:
        chunk = sock.recv(count - len(data))
        if not chunk:
            raise ValueError("TRUNCATED")
        data.extend(chunk)
    return bytes(data)


def send(sock, value):
    data = json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":")).encode("ascii")
    if not 0 < len(data) <= MAX_RESULT * 3 // 2:
        raise ValueError("RESPONSE_TOO_LARGE")
    sock.sendall(struct.pack("!I", len(data)) + data)


def failure(req, code):
    return {"protocol_version": VERSION, "request_id": req.get("request_id"),
            "stage": req.get("stage"), "state": "FAILED", "failure_code": code,
            "prompt_sha256": req.get("prompt_sha256"), "result_sha256": None,
            "result_b64": None, "receipt": {}}


def validate(value):
    fields = {"protocol_version", "request_id", "stage", "prompt_sha256",
              "prompt_b64", "timeout_seconds"}
    if type(value) is not dict or set(value) != fields:
        raise ValueError("REQUEST_FIELDS_INVALID")
    if value["protocol_version"] != VERSION:
        raise ValueError("PROTOCOL_VERSION_UNSUPPORTED")
    if type(value["request_id"]) is not str or ID_RE.fullmatch(value["request_id"]) is None:
        raise ValueError("REQUEST_ID_INVALID")
    if type(value["stage"]) is not str or STAGE_RE.fullmatch(value["stage"]) is None:
        raise ValueError("STAGE_INVALID")
    if type(value["timeout_seconds"]) is not int or value["timeout_seconds"] not in SUPPORTED_TIMEOUT_SECONDS:
        raise ValueError("TIMEOUT_INVALID")
    try:
        prompt = base64.b64decode(value["prompt_b64"], validate=True)
        prompt.decode("utf-8", errors="strict")
    except (ValueError, TypeError, UnicodeError) as error:
        raise ValueError("PROMPT_INVALID") from error
    if not 0 < len(prompt) <= MAX_PROMPT:
        raise ValueError("PROMPT_SIZE_INVALID")
    if hashlib.sha256(prompt).hexdigest() != value["prompt_sha256"]:
        raise ValueError("PROMPT_DIGEST_MISMATCH")
    return value, prompt


def terminate(proc):
    try:
        os.killpg(proc.pid, signal.SIGTERM)
    except ProcessLookupError:
        return
    try:
        proc.wait(timeout=1)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.wait()


def run(req, prompt, version, proxy_url=None):
    started = time.monotonic()
    try:
        with tempfile.TemporaryDirectory(prefix="stage11-codex-", dir=WORK) as temp:
            os.chmod(temp, 0o700)
            result_path = Path(temp) / "last-message.txt"
            argv = [CODEX, "exec", "--json", "--sandbox", "read-only",
                    "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
                    *(arg for feature in TOOLS_DISABLED for arg in ("--disable", feature)),
                    "-c", 'web_search="disabled"', "--model", MODEL, "-c",
                    'model_reasoning_effort="medium"', "--output-last-message",
                    str(result_path), "-"]
            env = {"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": str(STATE),
                   "CODEX_HOME": str(STATE / ".codex"), "TMPDIR": temp,
                   "LANG": "C.UTF-8"}
            if proxy_url:
                env.update({key: proxy_url for key in
                            ("HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY",
                             "https_proxy", "http_proxy", "all_proxy")})
            proc = subprocess.Popen(argv, cwd=temp, env=env, stdin=subprocess.PIPE,
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    start_new_session=True)
            try:
                stdout, _stderr = proc.communicate(input=prompt,
                                                   timeout=req["timeout_seconds"])
            except subprocess.TimeoutExpired:
                terminate(proc)
                return failure(req, "CODEX_TIMEOUT")
            if len(stdout) > MAX_EVENTS:
                return failure(req, "CODEX_EVENT_OUTPUT_TOO_LARGE")
            if proc.returncode != 0:
                return failure(req, "CODEX_EXIT_NONZERO")
            if not result_path.is_file() or result_path.is_symlink():
                return failure(req, "CODEX_RESULT_MISSING")
            result = result_path.read_bytes()
            result.decode("utf-8", errors="strict")
            if not 0 < len(result) <= MAX_RESULT:
                return failure(req, "CODEX_RESULT_SIZE_INVALID")
    except (OSError, UnicodeError, ValueError, subprocess.SubprocessError):
        return failure(req, "CODEX_RUNNER_ERROR")
    digest = hashlib.sha256(result).hexdigest()
    receipt = {"schema_version": 1, "request_id": req["request_id"],
               "stage": req["stage"], "prompt_sha256": req["prompt_sha256"],
               "result_sha256": digest, "model": MODEL,
               "reasoning_effort": EFFORT, "codex_cli_version": version,
               "sandbox": "read-only", "tools_disabled": list(TOOLS_DISABLED),
               "ephemeral": True, "timeout_seconds": req["timeout_seconds"],
               "elapsed_ms": int((time.monotonic() - started) * 1000),
               "exit_code": 0}
    return {"protocol_version": VERSION, "request_id": req["request_id"],
            "stage": req["stage"], "state": "COMPLETED", "failure_code": None,
            "prompt_sha256": req["prompt_sha256"], "result_sha256": digest,
            "result_b64": base64.b64encode(result).decode("ascii"),
            "receipt": receipt}


class Handler(socketserver.BaseRequestHandler):
    def handle(self):
        sock = self.request
        sock.settimeout(150)
        req = {}
        try:
            size = struct.unpack("!I", receive_exact(sock, 4))[0]
            if not 0 < size <= MAX_FRAME:
                send(sock, failure(req, "REQUEST_SIZE_INVALID"))
                return
            try:
                req, prompt = validate(json.loads(receive_exact(sock, size).decode("ascii")))
            except (UnicodeError, ValueError) as error:
                code = str(error)
                send(sock, failure(req, code if code.isupper() else "REQUEST_INVALID"))
                return
            if not BUSY.acquire(False):
                send(sock, failure(req, "RUNNER_BUSY"))
                return
            try:
                send(sock, self.server.execute(req, prompt))
            finally:
                BUSY.release()
        except (OSError, ValueError, TimeoutError):
            return


class Server(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
    daemon_threads = True
    block_on_close = False
    allow_reuse_address = False


def codex_version():
    env = {"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": str(STATE),
           "CODEX_HOME": str(STATE / ".codex"), "LANG": "C.UTF-8"}
    result = subprocess.run([CODEX, "--version"], stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            timeout=5, check=False, env=env)
    value = result.stdout.decode("ascii", errors="strict").strip()
    if result.returncode or not value.startswith("codex-cli "):
        raise RuntimeError("Codex CLI version preflight failed")
    return value


def main():
    if os.geteuid() == 0:
        raise RuntimeError("Codex runner must not run as root")
    WORK.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(WORK, 0o700)
    SOCKET.parent.mkdir(mode=0o770, parents=True, exist_ok=True)
    if SOCKET.exists() or SOCKET.is_symlink():
        raise RuntimeError("Codex socket already exists; inspect before restart")
    version = codex_version()
    if version != "codex-cli 0.172.0":
        raise RuntimeError("Codex CLI version differs from the pinned profile")
    server = Server(str(SOCKET), Handler)
    os.chmod(SOCKET, 0o660)
    server.execute = lambda req, prompt: run(req, prompt, version)
    try:
        server.serve_forever(poll_interval=0.5)
    finally:
        server.server_close()
        try:
            SOCKET.unlink()
        except FileNotFoundError:
            pass


def isolated_worker(proxy_path, mode):
    """Only this unprivileged, network-isolated process can read the login."""
    global STATE, WORK, CODEX
    STATE, WORK, CODEX = TRIAL_HOME, TRIAL_HOME / "work", TRIAL_CODEX
    if (os.geteuid() == 0 or set(os.getgroups()) != {os.getgid()}
            or socket.if_nameindex() != [(1, "lo")]
            or any(os.access(path, os.R_OK | os.X_OK) for path in PROTECTED)):
        raise RuntimeError("Codex worker isolation unavailable")
    version = codex_version()
    if version != "codex-cli 0.172.0":
        raise RuntimeError("Codex worker CLI version mismatch")
    env = {"PATH": "/usr/bin:/bin", "HOME": str(STATE), "CODEX_HOME": str(STATE / ".codex")}
    auth = subprocess.run([CODEX, "login", "status"], env=env,
                          capture_output=True, timeout=4, check=False)
    if auth.returncode or b"ChatGPT" not in auth.stdout + auth.stderr:
        raise RuntimeError("The trial identity needs a ChatGPT login")

    with socketserver.ThreadingTCPServer(("127.0.0.1", 0), Relay) as relay:
        relay.daemon_threads = True
        relay.unix_path = proxy_path
        threading.Thread(target=relay.serve_forever, daemon=True).start()
        proxy_url = f"http://127.0.0.1:{relay.server_address[1]}"
        if mode == "check":
            probe = subprocess.run(
                ["/usr/bin/curl", "--silent", "--output", "/dev/null", "--max-time", "4",
                 "--write-out", "%{http_connect}", "--proxy", proxy_url, "https://example.com/"],
                capture_output=True, check=False, timeout=5,
            )
            if probe.stdout != b"403":
                raise RuntimeError("Codex egress allowlist did not reject the non-OpenAI host")
            print("READY")
            return
        req, prompt = validate(json.loads(sys.stdin.buffer.read(MAX_FRAME + 1)))
        print(json.dumps(run(req, prompt, version, proxy_url)), flush=True)


def isolated_supervisor(directory):
    """Serve one private batch via the verified trial identity and egress proxy."""
    if os.geteuid() != 0:
        raise RuntimeError("The isolated supervisor needs systemd access")
    directory = Path(directory)
    if (directory.resolve() != directory or directory.parent != Path("/run")
            or not directory.name.startswith("s11-v2-")
            or directory.stat().st_uid != 0 or directory.stat().st_mode & 0o077):
        raise RuntimeError("Expected an owned private /run/s11-v2-* directory")
    gid = grp.getgrnam(TRIAL_USER).gr_gid
    with tempfile.TemporaryDirectory(prefix="s11-v2-worker-", dir="/run") as runtime:
        runtime = Path(runtime)
        os.chown(runtime, 0, gid)
        runtime.chmod(0o750)
        worker = runtime / "worker.py"
        worker.write_bytes(Path(__file__).read_bytes())
        os.chown(worker, 0, gid)
        worker.chmod(0o440)
        proxy_path = runtime / "proxy.sock"
        with socketserver.ThreadingUnixStreamServer(str(proxy_path), Proxy) as proxy:
            proxy.daemon_threads = True
            os.chown(proxy_path, 0, gid)
            proxy_path.chmod(0o660)
            threading.Thread(target=proxy.serve_forever, daemon=True).start()

            def launch(mode, payload=b""):
                attrs = [
                    f"User={TRIAL_USER}", f"Group={TRIAL_USER}", "PrivateNetwork=yes",
                    "PrivateTmp=yes", "ProtectHome=yes", "ProtectSystem=strict",
                    "NoNewPrivileges=yes", "CapabilityBoundingSet=", "UMask=0077",
                    "RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6 AF_NETLINK",
                    "InaccessiblePaths=" + " ".join("-" + item for item in PROTECTED),
                    f"ReadWritePaths={TRIAL_HOME}", f"WorkingDirectory={TRIAL_HOME}/work",
                    "RuntimeMaxSec=135s", "TimeoutStopSec=5s", "KillMode=control-group",
                    "LimitFSIZE=8388608",
                ]
                unit = "s11-v2-call-" + uuid.uuid4().hex
                argv = ["/usr/bin/systemd-run", "--quiet", "--wait", "--pipe", "--collect",
                        "--unit", unit, *(arg for attr in attrs for arg in ("-p", attr)),
                        "/usr/bin/python3", "-B", str(worker), "isolated-worker",
                        str(proxy_path), mode]
                return subprocess.run(argv, input=payload, capture_output=True,
                                      timeout=140, check=False)

            checked = launch("check")
            if checked.returncode or checked.stdout.strip() != b"READY":
                raise RuntimeError("Isolated Codex worker failed startup: " +
                                   checked.stderr.decode(errors="replace")[-1200:])

            def execute(req, _prompt):
                try:
                    completed = launch("run", json.dumps(req).encode("ascii"))
                    if completed.returncode:
                        return failure(req, "CODEX_ISOLATED_WORKER_FAILED")
                    return json.loads(completed.stdout)
                except (OSError, ValueError, subprocess.SubprocessError):
                    return failure(req, "CODEX_ISOLATED_WORKER_FAILED")

            with Server(str(directory / "runner.sock"), Handler) as server:
                (directory / "runner.sock").chmod(0o600)
                server.execute = execute
                signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
                print("ISOLATED_CODEX_SOCKET_READY", flush=True)
                server.serve_forever()


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "isolated-worker":
        isolated_worker(*sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "isolated-supervisor":
        isolated_supervisor(sys.argv[2])
    elif len(sys.argv) == 1:
        main()
    else:
        raise SystemExit("Unknown runner mode")
