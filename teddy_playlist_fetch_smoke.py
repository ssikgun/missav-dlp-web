"""Smoke test: the master playlist request goes only through the VPN proxy.

Uses fake clients and a local fake HTTP proxy only. No real site is contacted.
Run: python teddy_playlist_fetch_smoke.py
"""

import http.server
import re
import socket
import threading
from pathlib import Path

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
        return statuses
    raise AssertionError(f'expected stop: {status}')


def every_call_used_proxy(http):
    return all(kw.get('proxies') == {'http': PROXY, 'https': PROXY} for _, kw in http.calls)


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


class _FakeProxy(http.server.BaseHTTPRequestHandler):
    """Plain-HTTP forward proxy stand-in that answers by itself."""

    seen = []
    status = 200

    def do_GET(self):
        type(self).seen.append(self.path)
        body = PLAYLIST.encode() if type(self).status == 200 else b'blocked'
        self.send_response(type(self).status)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def check_real_client_with_fake_proxy():
    try:
        from curl_cffi import requests as curl_requests
    except ImportError:
        print('curl_cffi not installed: real-client fake-proxy check skipped')
        return

    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), _FakeProxy)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    proxy = f'http://127.0.0.1:{server.server_address[1]}'
    url = 'http://playlist.invalid/abc/playlist.m3u8'  # never resolvable directly

    def call(environ):
        statuses = []
        result = pf.fetch_master_playlist(
            curl_requests, url, BASE_HEADERS, TARGETS, lambda: None,
            lambda state, code: statuses.append((state, code)),
            environ=environ, log=lambda *a, **k: None,
        )
        return result, statuses

    try:
        _FakeProxy.seen, _FakeProxy.status = [], 200
        text, statuses = call({pf.PROXY_ENV: proxy})
        assert text == PLAYLIST and _FakeProxy.seen == [url] and statuses == [('ok', 200)]

        for code in (403, 429):
            _FakeProxy.seen, _FakeProxy.status = [], code
            try:
                call({pf.PROXY_ENV: proxy})
                raise AssertionError('expected stop')
            except pf.PlaylistFetchStopped as exc:
                assert exc.teddy_playlist_status == f'http_{code}'
            assert _FakeProxy.seen == [url], _FakeProxy.seen  # one request, no retry
    finally:
        server.shutdown()
        server.server_close()

    # proxy down: a closed local port. The target name cannot resolve, so a
    # direct attempt would show up as a different error; we expect proxy_error.
    sock = socket.socket()
    sock.bind(('127.0.0.1', 0))
    dead = f'http://127.0.0.1:{sock.getsockname()[1]}'
    sock.close()
    try:
        call({pf.PROXY_ENV: dead})
        raise AssertionError('expected stop')
    except pf.PlaylistFetchStopped as exc:
        assert exc.teddy_playlist_status == 'proxy_error'


if __name__ == '__main__':
    check_fake_clients()
    check_app_source()
    check_real_client_with_fake_proxy()
    print('playlist VPN-only fetch smoke test: OK')
