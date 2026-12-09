from pathlib import Path
import re


def require(value, name):
    if not value:
        raise AssertionError(name)


def rule(css, selector):
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", css, re.S):
        selectors = [part.strip() for part in match.group(1).split(",")]
        if selector in selectors:
            return match.group(2)
    raise AssertionError("missing CSS rule: " + selector)


def declaration(block, name, value, label):
    require(re.search(r"(?:^|;)\s*" + re.escape(name) + r"\s*:\s*"
                      + re.escape(value) + r"\s*(?:;|$)", block) is not None,
            label)


def main():
    template = Path(
        "templates/index.html"
    ).read_text(encoding="utf-8")
    script = Path(
        "templates/teddy-subtitle-status.js"
    ).read_text(encoding="utf-8")
    css = Path(
        "templates/teddy-subtitle-status.css"
    ).read_text(encoding="utf-8")
    backend = Path(
        "teddy_subtitle_status.py"
    ).read_text(encoding="utf-8")

    for token in (
        'id="subtitle-status-panel"',
        'id="subtitle-status-badge"',
        'id="subtitle-count-generated"',
        'id="subtitle-count-review-visible"',
        'id="subtitle-count-stage12-published"',
        'id="subtitle-count-pending"',
        'id="subtitle-count-retryable"',
        'id="subtitle-count-execution-failed"',
        'id="subtitle-count-correction-pending"',
        'id="subtitle-count-unresolved"',
    ):
        require(token in template, token)

    settings = template.split('id="page-settings"', 1)[1].split("</div>", 1)[0]
    require('id="subtitle-status-panel"' not in settings,
            "subtitle status panel must not remain in Settings")
    require('data-file-management-view="subtitle-status"' in template,
            "subtitle status tab missing from File Management")
    require("Stage11 검토본 생성" in template, "STAGE11_GENERATION_LABEL")
    require("검토 자막 있음 (최종 아님)" in template,
            "REVIEW_COPY_NOT_FINAL_LABEL")
    require("실행 실패" in template, "EXECUTION_FAILURE_LABEL")
    require("교정 대기 (구조화 근거 없음)" in template,
            "CORRECTION_PENDING_REQUIRES_EVIDENCE")
    require("Stage12 정본 게시 완료 기록" in template, "STAGE12_PUBLICATION_CONTEXT")
    require("data-file-management-panel=\"subtitle-status\"" in template,
            "subtitle status panel must be under File Management")

    require(
        "/api/subtitles/status" in backend,
        "STATUS_API",
    )
    require(
        "mode=ro" in backend,
        "READ_ONLY_SQLITE",
    )
    require(
        "/api/subtitles/status" in script,
        "STATUS_UI_FETCH",
    )
    require("stage12_publication" in script and "recorded_published" in script,
            "STAGE12_PUBLICATION_STATUS")
    require("review.visible" in script,
            "REVIEW_COPY_COUNT_REQUIRES_VISIBLE_REVIEW_TRACK")
    require("generation.execution_failed_count" in script,
            "EXECUTION_FAILURE_COUNT_FROM_EXPLICIT_REASON")
    require("generation.unresolved_unclassified_count" in script,
            "UNRESOLVED_NOT_ASSUMED_CORRECTION")
    require("교정 대기: 별도 구조화 기록 없음" in script,
            "CORRECTION_PENDING_NOT_INFERRED")
    require("review.retired" in script,
            "REVIEW_RETIRED_STATUS")
    require(
        "setInterval" in script,
        "STATUS_UI_POLL",
    )
    require("file-management-view-subtitle-status" in script,
            "STATUS_UI_ACTIVE_SUBTAB_GUARD")
    require("page-library" in script and "page-settings" not in script,
            "STATUS_UI_PAGE_LIFECYCLE")
    for traffic_light in ("🟢", "🔴", "⚪"):
        require(traffic_light not in script, "traffic-light status emoji remains")
    for label in (
        "⚙️ 자막 생성 중",
        "⏸ 자동 실행 예약 없음",
        "⚠️ 확인 필요",
        "⚠️ 상태 갱신 지연",
        "❗ 오류",
        "⚠️ 생성 상태 조회 실패",
    ):
        require(label in script, "missing semantic status label: " + label)
    require(
        ".subtitle-status-panel" in css,
        "STATUS_UI_STYLE",
    )

    # Light-theme values remain the base; dark mode uses the app/library palette.
    light_checks = (
        (".subtitle-status-panel", "background", "#f8fafc"),
        (".subtitle-status-panel", "border", "1px solid #e2e8f0"),
        (".subtitle-status-current", "color", "#334155"),
        (".subtitle-status-metric", "background", "#ffffff"),
        (".subtitle-status-badge", "background", "#e2e8f0"),
        (".subtitle-status-badge", "color", "#475569"),
    )
    for selector, name, value in light_checks:
        declaration(rule(css, selector), name, value,
                    "LIGHT_THEME_REGRESSION:" + selector + ":" + name)

    dark_checks = (
        ('html[data-theme="dark"] .subtitle-status-panel', "background", "#111827"),
        ('html[data-theme="dark"] .subtitle-status-panel', "border-color", "#273449"),
        ('html[data-theme="dark"] .subtitle-status-title', "color", "#f8fafc"),
        ('html[data-theme="dark"] .subtitle-status-current', "color", "#cbd5e1"),
        ('html[data-theme="dark"] .subtitle-status-metric', "background", "#1f2937"),
        ('html[data-theme="dark"] .subtitle-status-metric strong', "color", "#f8fafc"),
        ('html[data-theme="dark"] .subtitle-status-metric span', "color", "#94a3b8"),
        ('html[data-theme="dark"] .subtitle-status-foot', "color", "#94a3b8"),
        ('html[data-theme="dark"] .subtitle-status-badge', "background", "#1f2937"),
        ('html[data-theme="dark"] .subtitle-status-badge', "color", "#e5e7eb"),
        ('html[data-theme="dark"] .subtitle-status-badge.idle', "background", "#1f2937"),
        ('html[data-theme="dark"] .subtitle-status-badge.running', "background", "#1f2937"),
        ('html[data-theme="dark"] .subtitle-status-badge.attention', "background", "#1f2937"),
        ('html[data-theme="dark"] .subtitle-status-badge.stale', "background", "#1f2937"),
        ('html[data-theme="dark"] .subtitle-status-badge.error', "background", "#1f2937"),
        ('html[data-theme="dark"] .subtitle-status-badge.unavailable', "background", "#1f2937"),
    )
    for selector, name, value in dark_checks:
        declaration(rule(css, selector), name, value,
                    "DARK_THEME_CONTRACT:" + selector + ":" + name)

    require("@media (max-width: 680px)" in css
            and "grid-template-columns: repeat(2, minmax(0, 1fr))" in css,
            "NARROW_METRIC_GRID_REGRESSION")

    panel = template.split(
        'id="subtitle-status-panel"',
        1,
    )[1].split("</section>", 1)[0]

    require(
        "<button" not in panel,
        "STATUS_PANEL_READ_ONLY",
    )

    print("SUBTITLE_STATUS_UI_SMOKE=PASS")


if __name__ == "__main__":
    main()

