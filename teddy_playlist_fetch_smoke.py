"""Smoke test: the master playlist request goes only through the VPN proxy,
and an HTTP 403/429 on it stops the whole download task.

Uses fake clients and a local fake origin + fake HTTP proxy only. No real site
is contacted. Run: python teddy_playlist_fetch_smoke.py
"""

import http.client
import http.server
import os
import re
import socket
import sys
import threading
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
# In the image the overlay file sits next to this one; in a checkout it is in
# downloader_runtime_overlay/.
sys.path.append(str(HERE / 'downloader_runtime_overlay'))

import teddy_download_safety as safety
import teddy_playlist_fetch as pf


PROXY = 'http://vpn-proxy.test:8888'
ENV = {pf.PROXY_ENV: PROXY}
MASTER = 'https://playlist.invalid/abc/playlist.m3u8'
BASE_HEADERS = {'Referer': 'https://page.invalid/', 'Accept': '*/*'}
TARGETS = ['firefox135', 'firefox133']
PLAYLIST = '#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1\n720p/video.m3u8\n'


class FakeResponse:
    def __init__(self, status, text=''):
        self.status_code = status
        self.text = text


class FakeHttp:
    """Records every call; answers from a script (response or exception)."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.calls = []
        self.sessions = []
        self.closed = 0

    def Session(self, **kwargs):  # noqa: N802 - mirrors curl_cffi.requests.Session
        self.sessions.append(kwargs)
        return self

    def close(self):
        self.closed += 1

    def get(self, url, **kwargs):
        self.calls.append((url, kwargs))
        answer = self.answers.pop(0) if self.answers else FakeResponse(500)
        if isinstance(answer, Exception):
            raise answer
        return answer


def run(http, environ=ENV, **kwargs):
    statuses = []
    result = pf.fetch_master_playlist(
        http,
        MASTER,
        BASE_HEADERS,
        TARGETS,
        lambda: None,
        lambda state, code: statuses.append((state, code)),
        environ=environ,
        log=lambda *a, **k: None,
        **kwargs,
    )
    return result, statuses


def expect_stop(http, status, environ=ENV):
    statuses = []
    try:
        pf.fetch_master_playlist(
            http, MASTER, BASE_HEADERS, TARGETS, lambda: None,
            lambda state, code: statuses.append((state, code)),
            environ=environ, log=lambda *a, **k: None,
        )
    except pf.PlaylistFetchStopped as exc:
        assert exc.teddy_playlist_status == status, exc.teddy_playlist_status
        blocked = status in ('http_403', 'http_429')
        # 403/429 carry an explicit stop marker + status code, not just text
        assert exc.teddy_stops_task is blocked, exc.teddy_stops_task
        if blocked:
            assert exc.teddy_playlist_http_status == int(status[5:])
            assert safety.failure_kind(exc) == safety.PLAYLIST_BLOCKED_KIND
        else:
            assert exc.teddy_playlist_http_status is None
            assert safety.failure_kind(exc) == ''  # existing retry policy stays
        return statuses
    raise AssertionError(f'expected stop: {status}')


def used_vpn_only_session(http):
    """Every request went through one session that ignores proxy env settings."""
    if len(http.sessions) != 1 or http.closed != 1:
        return False
    kwargs = http.sessions[0]
    return kwargs.get('trust_env') is False and '' in (kwargs.get('curl_options') or {}).values()


def every_call_used_proxy(http):
    return used_vpn_only_session(http) and all(
        kw.get('proxies') == {'http': PROXY, 'https': PROXY} for _, kw in http.calls
    )


def check_fake_clients():
    # 1. normal playlist arrives through the proxy, one request only
    http = FakeHttp(FakeResponse(200, PLAYLIST))
    text, statuses = run(http)
    assert text == PLAYLIST
    assert len(http.calls) == 1 and every_call_used_proxy(http)
    assert statuses == [('ok', 200)]

    # cookie/UA (existing cookie setting) are passed unchanged, still via proxy
    http = FakeHttp(FakeResponse(200, PLAYLIST))
    run(http, cookie='cf_clearance=x', ua='UA-x')
    headers = http.calls[0][1]['headers']
    assert headers['Cookie'] == 'cf_clearance=x' and headers['User-Agent'] == 'UA-x'
    assert every_call_used_proxy(http)

    # 2. proxy setting missing or blank: nothing is sent at all
    for env in ({}, {pf.PROXY_ENV: '   '}):
        http = FakeHttp(FakeResponse(200, PLAYLIST))
        statuses = expect_stop(http, 'proxy_missing', environ=env)
        assert http.calls == [] and statuses == [('proxy_missing', None)]

    # 3. proxy down: every attempt goes to the proxy, none without it, then stop
    http = FakeHttp(ConnectionError('proxy refused'), ConnectionError('proxy refused'))
    statuses = expect_stop(http, 'proxy_error')
    assert len(http.calls) == len(TARGETS) and every_call_used_proxy(http)
    assert statuses == [('proxy_error', None)]

    # 4/5. 403 and 429: recorded, stopped after the first answer, no retry
    for code in (403, 429):
        http = FakeHttp(FakeResponse(code), FakeResponse(200, PLAYLIST))
        statuses = expect_stop(http, f'http_{code}')
        assert len(http.calls) == 1 and every_call_used_proxy(http)
        assert statuses == [(f'http_{code}', code)]

    # other unusable answers keep the old behaviour (try next fingerprint, then None)
    http = FakeHttp(FakeResponse(200, 'not a playlist'), FakeResponse(503))
    text, statuses = run(http)
    assert text is None and len(http.calls) == 2 and every_call_used_proxy(http)
    assert statuses == []


def check_stop_marker_survives_ytdlp():
    """yt-dlp wraps extractor errors; the task handler must still see the marker."""
    from yt_dlp.utils import DownloadError

    stop = pf.PlaylistFetchStopped('blocked', 'http_403', http_status=403, stops_task=True)
    wrapped = DownloadError('ERROR: blocked', exc_info=(type(stop), stop, None))
    assert safety.failure_kind(wrapped) == safety.PLAYLIST_BLOCKED_KIND
    assert safety.playlist_block_http_status(wrapped) == 403
    chained = RuntimeError('outer')
    chained.__cause__ = stop
    assert safety.failure_kind(chained) == safety.PLAYLIST_BLOCKED_KIND
    # the text alone ("HTTP 403") is never enough: only the explicit marker counts
    assert safety.failure_kind(Exception('HTTP Error 403: Forbidden')) == ''
    soft = pf.PlaylistFetchStopped('no proxy', 'proxy_missing')
    assert safety.failure_kind(DownloadError('x', exc_info=(type(soft), soft, None))) == ''


def check_cdn():
    uid = '11111111-2222-3333-4444-555555555555'
    current = f'https://c.surrit.com/{uid}/playlist.m3u8'
    old = current.replace('c.surrit', 'surrit')
    assert pf.missav_master_url('', uid) == current
    assert pf.missav_master_url(f'"{old}"', uid) == old
    escaped = current.replace('/', r'\/')
    page = f'"{old}" "{escaped}?a=1&amp;b=2"'
    assert pf.missav_master_url(page, uid) == current + '?a=1&b=2'
    assert pf.missav_master_url(old.replace('11111111', '22222222'), uid) == current
    variant = current.replace('playlist.', '720p/playlist.')
    for line in ('720p/playlist.m3u8', f'/{uid}/720p/playlist.m3u8', variant):
        assert pf.missav_variant_url(current + '?token=x', line) == variant
    assert safety.hls_playlist_identity(variant, '#EXTM3U\n1.ts')[1][0] == variant.replace('playlist.m3u8', '1.ts')
    for bad in ('//outside.invalid/a', 'http://surrit.com/a', 'https://x@c.surrit.com/a'):
        try:
            pf.missav_variant_url(current, bad)
        except ValueError:
            continue
        raise AssertionError(bad)


def check_app_source():
    src = Path(__file__).with_name('app.py').read_text(encoding='utf-8')
    start = src.index('class MyCustomMissAV(InfoExtractor):')
    end = src.index('\n# --- surrit.com', start)
    extractor = src[start:end]
    # the yt-dlp re-query (which runs with proxy None) is gone from the extractor
    assert '_extract_m3u8_formats' not in extractor
    # playlist uses the unwrapped client captured before the route wrapper exists
    assert 'teddy_playlist_fetch.fetch_master_playlist(' in extractor
    assert 'PLAYLIST_HTTP,' in extractor
    assert re.search(r'^PLAYLIST_HTTP = cffi_requests$', src, re.M)
    assert 'cffi_requests.get(master_url' not in extractor
    # auto re-queue skips tasks whose playlist was refused (403/429)
    monitor = src[src.index('def auto_retry_monitor('):src.index('\nload_tasks()')]
    assert "t.get('error_kind') == teddy_download_safety.PLAYLIST_BLOCKED_KIND" in monitor

    boot = Path(__file__).with_name('teddy_bootstrap.py').read_text(encoding='utf-8')
    dispatch = boot[boot.index('def _dispatch_download('):boot.index('def _dispatch_download_guarded(')]
    blocked = dispatch.index("result.get('error_kind') == teddy_download_safety.PLAYLIST_BLOCKED_KIND")
    # it returns before any proxy retry or route fallback decision
    assert dispatch.index('return', blocked) < dispatch.index('teddy_routing.should_fallback(')


class _FakeNet:
    """Local fake origin plus a fake forward proxy, with hit counters."""

    def __init__(self):
        self.status = 200
        self.origin_direct = 0
        self.origin_via_proxy = 0
        self.proxy_requests = 0
        self.lock = threading.Lock()
        net = self

        class Origin(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                via_proxy = self.headers.get('X-Smoke-Proxy') == '1'
                with net.lock:
                    if via_proxy:
                        net.origin_via_proxy += 1
                    else:
                        net.origin_direct += 1
                body = PLAYLIST.encode() if net.status == 200 else b'blocked'
                self.send_response(net.status)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.origin = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Origin)
        origin_port = self.origin.server_address[1]

        class Proxy(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                with net.lock:
                    net.proxy_requests += 1
                target = urllib.parse.urlsplit(self.path)
                conn = http.client.HTTPConnection('127.0.0.1', origin_port, timeout=5)
                conn.request('GET', target.path or '/', headers={'X-Smoke-Proxy': '1'})
                answer = conn.getresponse()
                body = answer.read()
                self.send_response(answer.status)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.proxy = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Proxy)
        for server in (self.origin, self.proxy):
            threading.Thread(target=server.serve_forever, daemon=True).start()
        # an origin a direct connection could really reach, so a bypass would count
        self.url = f'http://127.0.0.1:{origin_port}/abc/playlist.m3u8'
        self.proxy_url = f'http://127.0.0.1:{self.proxy.server_address[1]}'

    def reset(self, status=200):
        with self.lock:
            self.status = status
            self.origin_direct = self.origin_via_proxy = self.proxy_requests = 0

    def close(self):
        for server in (self.origin, self.proxy):
            server.shutdown()
            server.server_close()


def _closed_port_url():
    sock = socket.socket()
    sock.bind(('127.0.0.1', 0))
    url = f'http://127.0.0.1:{sock.getsockname()[1]}'
    sock.close()
    return url


def check_real_client_with_fake_proxy():
    try:
        from curl_cffi import requests as curl_requests
    except ImportError:
        print('curl_cffi not installed: real-client fake-proxy check skipped')
        return

    net = _FakeNet()
    dead_proxy = _closed_port_url()

    def call(proxy):
        statuses = []
        try:
            result = pf.fetch_master_playlist(
                curl_requests, net.url, BASE_HEADERS, TARGETS, lambda: None,
                lambda state, code: statuses.append(state),
                environ={pf.PROXY_ENV: proxy} if proxy else {}, log=lambda *a, **k: None,
            )
            return ('playlist' if result == PLAYLIST else result), statuses
        except pf.PlaylistFetchStopped as exc:
            return 'stop:' + exc.teddy_playlist_status, statuses

    names = ('NO_PROXY', 'no_proxy', 'HTTP_PROXY', 'http_proxy', 'HTTPS_PROXY', 'https_proxy', 'ALL_PROXY', 'all_proxy')
    saved = {name: os.environ.get(name) for name in names}
    try:
        for name in names:
            os.environ.pop(name, None)
        for env_name in (None, 'NO_PROXY', 'no_proxy'):
            if env_name:
                os.environ[env_name] = '*'  # would make libcurl skip an explicit proxy
            cases = [
                ('normal', net.proxy_url, 200, 'playlist', 1),
                ('missing', None, 200, 'stop:proxy_missing', 0),
                ('proxy down', dead_proxy, 200, 'stop:proxy_error', 0),
                ('403', net.proxy_url, 403, 'stop:http_403', 1),
                ('429', net.proxy_url, 429, 'stop:http_429', 1),
            ]
            for label, proxy, status, expected, via_proxy in cases:
                net.reset(status)
                outcome, _ = call(proxy)
                where = f'{label} (env {env_name or "none"})'
                assert outcome == expected, (where, outcome)
                assert net.origin_direct == 0, (where, 'direct request reached origin')
                assert net.origin_via_proxy == via_proxy, (where, net.origin_via_proxy)
                assert net.proxy_requests == via_proxy, (where, net.proxy_requests)
            if env_name:
                os.environ.pop(env_name, None)
    finally:
        net.close()
        for name, value in saved.items():
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value


if __name__ == '__main__':
    check_cdn()
    check_fake_clients()
    check_stop_marker_survives_ytdlp()
    check_app_source()
    check_real_client_with_fake_proxy()
    print('playlist VPN-only fetch smoke test: OK')
