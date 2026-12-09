(function () {
    'use strict';

    const STATUS_LABELS = {
        running: '⚙️ 자막 생성 중',
        starting: '🔄 자동 진입 중',
        finishing: '⏳ 생성 후처리 중',
        waiting: '⏳ 자동 실행 대기',
        unscheduled: '⏸ 자동 실행 예약 없음',
        idle: '✅ 진행 작업 없음',
        attention: '⚠️ 확인 필요',
        stale: '⚠️ 상태 갱신 지연',
        error: '❗ 오류',
        unavailable: '⚠️ 생성 상태 조회 실패'
    };

    function byId(id) {
        return document.getElementById(id);
    }

    function number(value) {
        const parsed = Number(value);
        return Number.isFinite(parsed) ? parsed : 0;
    }

    function formatTime(value) {
        if (!value) return '기록 없음';
        const date = new Date(value);
        if (Number.isNaN(date.getTime())) return String(value);
        return date.toLocaleString('ko-KR', {
            month: '2-digit',
            day: '2-digit',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
    }

    function render(data) {
        const badge = byId('subtitle-status-badge');
        const current = byId('subtitle-status-current');
        const foot = byId('subtitle-status-foot');
        if (!badge || !current || !foot) return;

        const generation = data.generation_queue || null;
        const status = String(
            generation ? generation.status : (data.status || 'unavailable')
        );
        const badgeStatus = status === 'waiting'
            ? 'idle'
            : (status === 'unscheduled'
                ? 'attention'
                : (status === 'starting' || status === 'finishing' ? 'running' : status));
        badge.className = 'subtitle-status-badge ' + badgeStatus;
        badge.textContent = STATUS_LABELS[status] || STATUS_LABELS.unavailable;

        if (!generation) {
            current.textContent =
                data.message || '실시간 Stage11 생성 상태를 확인할 수 없습니다.';
        } else if (status === 'running') {
            current.textContent = generation.current_dvd_id
                ? '현재 생성 중: ' + generation.current_dvd_id
                : '자동 생성 작업을 시작하고 있습니다.';
        } else if (status === 'starting') {
            current.textContent = generation.next_dvd_id
                ? '자동 실행 진입 중: ' + generation.next_dvd_id
                : '대기열에서 다음 작품을 선택하고 있습니다.';
        } else if (status === 'finishing') {
            current.textContent = generation.latest_generated_dvd_id
                ? generation.latest_generated_dvd_id
                    + ' 검토용 JA/KO SRT 생성 완료 · 게시/표시 후처리 중'
                : '자막 생성 후처리 중입니다.';
        } else if (status === 'waiting') {
            current.textContent = generation.next_dvd_id
                ? '자동 시작 대기: ' + generation.next_dvd_id
                : '생성 대기열을 확인하고 있습니다.';
        } else if (status === 'unscheduled') {
            current.textContent = generation.next_dvd_id
                ? '대기 중: ' + generation.next_dvd_id
                    + ' · 자동 실행 타이머가 꺼져 있어 시작 예약이 없습니다.'
                : '자동 실행 타이머가 꺼져 있어 대기 작업이 시작되지 않습니다.';
        } else if (status === 'stale') {
            current.textContent = generation.current_dvd_id
                ? generation.current_dvd_id
                    + ' 실행 기록은 있으나 최신 실행 상태를 확인할 수 없습니다.'
                : '상태 갱신이 지연되어 실행 여부를 확인할 수 없습니다.';
        } else if (status === 'attention') {
            current.textContent = '생성 대기열에 확인이 필요한 실패 항목이 있습니다.';
        } else {
            current.textContent = generation.latest_generated_dvd_id
                ? '현재 실행 중인 작품 없음 · 최근 검토본 생성: '
                    + generation.latest_generated_dvd_id
                : '현재 실행 중인 작품이 없습니다.';
        }

        const counts = generation ? (generation.counts || {}) : {};
        const failedByStatus = Object.keys(counts).reduce(function (sum, key) {
            return key.indexOf('FAILED') === 0
                ? sum + number(counts[key])
                : sum;
        }, 0);
        const failed = generation
            && Number.isInteger(generation.execution_failed_count)
            && generation.execution_failed_count >= failedByStatus
            ? number(generation.execution_failed_count)
            : failedByStatus;
        const unresolved = generation
            && Number.isInteger(generation.unresolved_unclassified_count)
            && generation.unresolved_unclassified_count >= 0
            ? number(generation.unresolved_unclassified_count)
            : number(counts.UNRESOLVED);
        byId('subtitle-count-generated').textContent = number(counts.GENERATED);
        byId('subtitle-count-pending').textContent = number(counts.PENDING);
        byId('subtitle-count-retryable').textContent = number(counts.RUNNING);
        byId('subtitle-count-execution-failed').textContent = failed;
        byId('subtitle-count-unresolved').textContent = unresolved;
        const stage12 = data.stage12_publication;
        byId('subtitle-count-stage12-published').textContent = stage12
            && Number.isInteger(stage12.recorded_published)
            && stage12.recorded_published >= 0
            ? number(stage12.recorded_published)
            : '-';

        const review = data.review_queue;
        byId('subtitle-count-review-visible').textContent = review
            && Number.isInteger(review.visible)
            && review.visible >= 0
            ? number(review.visible)
            : '-';
        byId('subtitle-count-correction-pending').textContent = '—';
        let footText = '생성 상태 갱신: '
            + formatTime(generation && generation.updated_at)
            + ' · 마지막 대기열 변경: '
            + formatTime(generation && generation.last_activity_at);
        if (generation) {
            footText += ' · Stage11 자동 실행 타이머: '
                + (generation.timer_active ? '활성' : '비활성 (' + generation.timer_state + ')');
        }
        footText += ' · 교정 대기: 별도 구조화 기록 없음';
        if (review) {
            footText += ' · 검토본 게시/표시(별도 단계): Jellyfin 표시 '
                + number(review.visible)
                + ' · 정본 게시 후 정리 '
                + number(review.retired)
                + ' · 생성 후 표시 대기 '
                + number(review.generated)
                + ' · 게시 처리 중 '
                + number(review.running)
                + ' · 게시 대기 '
                + number(review.pending)
                + ' · 보류 '
                + number(review.held);
        } else {
            footText += ' · 검토본 게시/표시 상태 조회 불가';
        }
        foot.textContent = footText;
    }

    async function loadSubtitleStatus() {
        let response;
        let data;
        try {
            response = await fetch('/api/subtitles/status', { cache: 'no-store' });
            data = await response.json();
        } catch (error) {
            data = {
                status: 'unavailable',
                message: '상태 응답을 읽을 수 없습니다.'
            };
        }
        if (!response.ok && !data.status) data.status = 'unavailable';
        render(data);
    }

    window.loadSubtitleStatus = loadSubtitleStatus;
    document.addEventListener('DOMContentLoaded', function () {
        function isStatusViewActive() {
            const page = byId('page-library');
            const panel = byId('file-management-view-subtitle-status');
            return Boolean(
                page && page.classList.contains('active')
                && panel && !panel.hidden
            );
        }
        document.addEventListener('subtitle-status-activate', loadSubtitleStatus);
        setInterval(function () {
            if (isStatusViewActive()) loadSubtitleStatus();
        }, 10000);
    });
})();

