"""MissAV master playlist (m3u8) fetch that only ever goes through the VPN proxy.

The page fetch, segment downloads, subtitles and cookie settings are handled
elsewhere and are not changed here. This module only decides how the single
master-playlist request is sent:

- always through the configured ``GLUETUN_PROXY_URL`` (no route wrapper, no
  public proxy, no direct connection);
- if the setting is missing, nothing is sent and the lookup stops;
- if the proxy cannot be reached, the lookup stops (no direct fallback);
- ``NO_PROXY`` / ``no_proxy`` in the environment cannot send it around the
  proxy: libcurl would otherwise skip an explicit proxy for matching hosts
  (``*`` matches all), so the request uses its own session with environment
  proxy settings off and an empty no-proxy list;
- HTTP 403 / 429 is recorded and the lookup stops at once (no further TLS
  fingerprint, cookie or yt-dlp retry). The raised error also carries an
  explicit ``teddy_stops_task`` marker and the status code, so the download
  task handler stops the whole task (no route fallback, no auto re-queue)
  without having to read the error text.
"""

import os
import re
from html import unescape
from urllib.parse import urljoin, urlsplit

from yt_dlp.utils import ExtractorError


PROXY_ENV = 'GLUETUN_PROXY_URL'
BLOCK_STATUSES = (403, 429)


class PlaylistFetchStopped(ExtractorError):
    """The playlist lookup was stopped on purpose; callers must not retry it.

    ``teddy_stops_task`` is True only for HTTP 403/429: then the whole download
    task must stop. Other stops (missing/failed proxy, unusable playlist) keep
    the task's existing retry policy.
    """

    def __init__(self, msg, status, http_status=None, stops_task=False):
        super().__init__(msg, expected=True)
        self.teddy_playlist_status = status
        self.teddy_playlist_http_status = http_status
        self.teddy_stops_task = bool(stops_task)


def proxy_url_from_env(environ=None):
    environ = os.environ if environ is None else environ
    value = str(environ.get(PROXY_ENV) or '').strip()
    return value or None


def open_vpn_only_session(http):
    """Session for the playlist request that ignores every proxy env setting.

    ``trust_env=False`` and an explicit empty ``NOPROXY`` both stop libcurl from
    reading ``NO_PROXY``/``no_proxy`` (which would bypass the explicit proxy) and
    ``HTTP(S)_PROXY``/``ALL_PROXY``. Setting NOPROXY ourselves keeps this true on
    older curl_cffi versions whose ``trust_env=False`` does not set it.
    """
    try:
        from curl_cffi import CurlOpt
        options = {CurlOpt.NOPROXY: ''}
    except Exception:  # fake clients in tests
        options = {'NOPROXY': ''}
    return http.Session(trust_env=False, curl_options=options)


def fetch_master_playlist(
    http,
    master_url,
    base_headers,
    impersonate_targets,
    check_state,
    record_status,
    cookie=None,
    ua=None,
    environ=None,
    log=print,
):
    """Return the playlist text, None for an unusable 2xx/5xx answer, or raise.

    ``http`` must be the plain curl_cffi requests module (not the route-aware
    wrapper), so the explicit proxy below cannot be replaced by another route.
    """
    proxy_url = proxy_url_from_env(environ)
    if not proxy_url:
        record_status('proxy_missing', None)
        raise PlaylistFetchStopped(
            f'재생 목록 요청 중단: {PROXY_ENV} 설정이 없어 VPN 없이 요청하지 않습니다.',
            'proxy_missing',
        )
    proxies = {'http': proxy_url, 'https': proxy_url}

    tag = 'm3u8+cf' if cookie else 'm3u8'
    session = open_vpn_only_session(http)
    try:
        return _fetch_with_session(
            session, master_url, base_headers, impersonate_targets, check_state,
            record_status, proxies, tag, cookie, ua, log,
        )
    finally:
        close = getattr(session, 'close', None)
        if callable(close):
            close()


def _fetch_with_session(
    session, master_url, base_headers, impersonate_targets, check_state,
    record_status, proxies, tag, cookie, ua, log,
):
    connection_errors = 0
    for tgt in impersonate_targets:
        check_state()
        headers = dict(base_headers)
        if cookie:
            headers['Cookie'] = cookie
        if ua:
            headers['User-Agent'] = ua
        try:
            response = session.get(
                master_url,
                impersonate=tgt,
                timeout=15,
                headers=headers,
                proxies=proxies,
            )
        except ExtractorError:
            raise
        except Exception as exc:
            check_state()
            connection_errors += 1
            log(f'⚠️ m3u8 fetch ({tgt}, VPN) 실패: {exc}', flush=True)
            continue

        check_state()
        status = int(getattr(response, 'status_code', 0) or 0)
        log(f'[{tag}] {tgt} 응답코드(VPN): {status}', flush=True)
        if status in BLOCK_STATUSES:
            record_status(f'http_{status}', status)
            raise PlaylistFetchStopped(
                f'재생 목록 요청이 HTTP {status} 응답으로 거부되어 이번 조회를 중단합니다. (VPN 경유, 재시도 없음)',
                f'http_{status}',
                http_status=status,
                stops_task=True,
            )
        if status == 200 and '#EXTM3U' in (response.text or ''):
            record_status('ok', status)
            return response.text

    check_state()
    if connection_errors and connection_errors == len(impersonate_targets):
        record_status('proxy_error', None)
        raise PlaylistFetchStopped(
            '재생 목록 요청 중단: VPN 프록시에 연결하지 못했습니다. 직접 연결로 넘어가지 않습니다.',
            'proxy_error',
        )
    return None


def missav_master_url(page, video_uuid):
    """Choose a source before the single VPN lookup. Never retry a refusal."""
    if not re.fullmatch(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}', video_uuid):
        raise ValueError('Invalid video UUID')
    path = f'/{video_uuid}/playlist.m3u8'
    source = unescape(page.replace(r'\/', '/'))
    for host in ('c.surrit.com', 'surrit.com'):
        url = 'https://' + host + path
        match = re.search(r"""(?:^|["'\s=])(""" + re.escape(url)
                          + r"""(?:\?[^\s"'<>\\#]*)?)(?=["'\s<>#]|$)""", source)
        if match:
            return match.group(1)
    # Packed pages may expose only the video UUID.
    return 'https://c.surrit.com' + path


def missav_variant_url(master, line):
    url = urljoin(master, line)
    parsed = urlsplit(url)
    if (parsed.scheme != 'https' or parsed.netloc not in ('surrit.com', 'c.surrit.com')
            or '\\' in url or parsed.fragment):
        raise ValueError('지원하지 않는 화질별 재생 목록 주소입니다.')
    return url
