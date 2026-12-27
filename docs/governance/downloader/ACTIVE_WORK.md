# Downloader non-subtitle workstream — active work

## 2026-12-27 KST — DLCDN-001 user confirms download working

After the 1080p selection and HTTP 200, Teddy confirmed working download. Final MP4 and NAS transfer not separately verified. No further download intervention. Both Selkies snapshots show labwc and Xwayland without Chrome, with separate persistent profile mounts and old Singleton links. Cause unconfirmed, no browser changes.

## 2026-12-27 KST — DLCDN-001 live playlist acceptance PASS

Teddy supplied post-deployment CT108 logs. VPN-only master request to c.surrit.com returned 200, status ok. 360/480/720/1080p resolved on that host. Selected 1080p and entered 16-worker parts download with 2147 segments, zero completed at initial log. Prior master 403 resolved for this test. Segment completion, MP4 and final transfer not yet observed. Do not redeploy or restart the job. Selkies diagnosis remains separate.

## 2026-12-27 KST — DLCDN-001 CT108 deployment PASS (operator transcript)

Teddy ran 4668543a deployment with a75aa082 runtime changes. BUILD PASS and DEPLOY PASS for sha256:fadbb82605a586eed107a0c7e0e5d5d5144efca4d93990ff93d3366894a38d2a. Script checked HTTP, selected config parity and blocked-job/empty MP4 queue. Backup /opt/missav-dlp-web/backups/dlcdn001/20261227-205604/ contains rollback.sh (not exercised). Do not repeat deployment. Real download and 403 resolution NOT_TESTED. Selkies issue remains separate and unresolved. No browser changes.

## 2026-12-27 KST — DLCDN-001 Compose inputs

CT108 reached config rendering and stopped before docker stop. Restore known Compose inputs from live GroupAdd and TEDDY_PUBLIC_ORIGIN plus explicit gluetun.env for render, promotion and rollback. Synthetic input validation and rollback quoting passed. CT108 build and deployment pending.

## 2026-12-27 KST — DLCDN-001 preflight correction

CT108 stopped at the first docker top check before any container stop/build. Include required PID column and exclude it from thread comparison. Supplied process layout and extra-process rejection passed in a local fixture. Deployment pending.

## 2026-12-27 KST — DLCDN-001 CT108 preparation

Operator reports resume-fix-live-a35f683 (a8d2337c2a20), both old source hashes matched, playlist_blocked x1, MP4 queue empty. Prepared deploy/dlcdn001.py for exclusive CT108 maintenance using the local original image plus exactly two tracked files from a75aa082, retaining original Compose inputs. Syntax and wrong-host rejection verified, actual build/deploy and recovery NOT RUN. PC Selkies logged zero display size and aborted video startup. Both browser processes absent in snapshot, no proven lock cause. No browser mutation.

## 2026-12-27 KST — DLCDN-001 source checkpoint

Teddy reported CT108 VPN master http_403 on surrit.com. Prefer an explicit matching c.surrit.com playback URL, retain explicit legacy URL, use current host for UUID-only pages. Resolve variants against the selected master. No 403/429 retry or route change. Local fake-client and loopback proxy smoke including CDN paths and HLS identity PASS, extraction pause and app checksum PASS. Live cause, image build, CT108 deployment and real lookup pending. Preserve existing task data. Additional user request for read-only VPN Browser black-screen diagnosis, no service restart authorized by this record.

## 2026-12-27 KST — DLCDN-001 (Teddy option 1)

CT108 reported master playlist HTTP 403 on surrit.com via VPN. Approved GitHub registration, MissAV playlist URL compatibility fix, regression testing and guarded CT108 downloader-only build/deployment with rollback. Preserve VPN-only master lookup, terminal 403/429, ownership, existing tasks, media and partial downloads. No automatic job replay, unrelated services or contract changes. Acceptance requires correct playlist resolution, existing safety checks, deployed health and successful real playback-list lookup reported separately. Next decision after verification.

## 2026-11-11 — P05 / DLDWS-001 shared task formally COMPLETED (Teddy-approved)

- **Decision and authority:** Teddy approved P05 closeout after read-only acceptance review, then explicitly approved a temporary Governance task for two-workstream and router closeout. `GOV-009` was activated at `9fa7abfd47ab5f3b1a0bacfbfe254ba1ce495a67` (canonical GitHub readback PASS). The historical `DLDWS-001` task is `COMPLETED`; current task metadata changes to `INACTIVE / NONE`.
- **Scoped accepted evidence:** Existing FNS-267 download→MP4→NAS/Jellyfin and NFO/poster real user verification PASS on the historical image; Writer synthetic socket lifecycle/race safety tests and earlier Writer operation/listener evidence PASS within prior scopes; P04 five duplicate-pair source consolidation, full Dockerfile build, targeted single-container production promotion of `sha256:d0905b9116e14f21951da8ed6bef56a396fac442b80e2ef236370ffaba88e666` and new-image Python/SpoofDPI localhost listener plus internal/host HTTP 302 smoke PASS.
- **Not tested in the new P04 image:** `NEW_IMAGE_REAL_DOWNLOAD=NOT_RUN`, `EXTERNAL_SPOOFDPI_FETCH=NOT_RUN`, `NEW_IMAGE_WRITER_CONNECTION=NOT_VERIFIED`, `ROLLBACK_EXECUTION=NOT_TESTED`. Historic E2E/synthetic PASS does not mean new-image E2E PASS. This closeout does not authorize or perform any new download, Writer socket change, NAS/DB/Jellyfin writes, data cleanup, build, restart or unrelated workstream change.
- **Future scope:** Previous task evidence and all old backup/image protection remain. Future Downloader/Writer work requires a newly registered approved task ID. Independent `DLSS-001`, `DLSPD-001`, `DLFR-001`, `DLHLS-001`, `STG9MEDIA-001`, `S11-WX011` continue unchanged.


## 2026-11-11 — DLDWS-001 P04 post-deployment SpoofDPI and web smoke PASS (no media trial)

- **Direct Teddy CT108 read-only verification:** After the approved targeted Docker release, the exact deployed container `5a0e80ca763140bdd0fd54a5c4e8f7c28c4de8d31c7669145a3fd7ee813be31c` remained running on image `sha256:d0905b9116e14f21951da8ed6bef56a396fac442b80e2ef236370ffaba88e666`; the prior image `sha256:99e9223b558ac048d650b4613479f4923eb4ec34f3c6489e59a0f5ae9a10f07c` remained available for recovery. `docker top` showed both Python and `spoofdpi`, including `PYTHON_AND_SPOOFDPI=PASS`.
- **Listener and web:** The **new** container's SpoofDPI local TCP listener at `127.0.0.1:8080` was OPEN, internal `127.0.0.1:5000/` GET returned HTTP 302, and host `127.0.0.1:58000/` returned HTTP 302. Stage9 timer remained `active/waiting`. `P04_POST_DEPLOY_SMOKE=PASS`, `MUTATIONS=0` for this check.
- **Completion boundary:** P04 five-pair canonical code/structure consolidation, full Dockerfile build, scoped image rollout and startup/HTTP/SpoofDPI-listener smoke are **PASS**. This is **not** proof of proxied external fetch, real download, remux, NAS/Jellyfin or rollback: `REAL_DOWNLOAD_TEST=NOT_RUN`, `ROLLBACK_EXECUTION=NOT_TESTED`; do not alter jobs, data, Stage9/11/12 or sidecars for this documentation update.

## 2026-11-11 — DLDWS-001 P04 canonical image targeted production deployment PASS (real download NOT RUN)

- **Separate Teddy authorization:** After P04 five-pair canonical single-source promotion, corrected-smoke full Dockerfile build, and bounded image-content comparison, Teddy explicitly said `응 이제 운영 배포 승인 할께.` The authorized operation was a single `missav-dlp-web` image-only Compose cutover; it did not authorize media/NAS/DB/Jellyfin writes, failed-job retries, another build, image pruning, or any Stage9/11/12/Writer/sidecar modification.
- **Direct CT108 production execution:** Prior running container `6fe1841f2b66b43a8016a9483b6e0017d2c23c12c3b48c692937e3eff83e634f` on `sha256:99e9223b558ac048d650b4613479f4923eb4ec34f3c6489e59a0f5ae9a10f07c` was replaced with container `5a0e80ca763140bdd0fd54a5c4e8f7c28c4de8d31c7669145a3fd7ee813be31c` on previously built immutable image `sha256:d0905b9116e14f21951da8ed6bef56a396fac442b80e2ef236370ffaba88e666` (tag `dlss001-fullsource-retest:41581f5-20261111`). The approved command applied a final image-only override using `docker compose up -d --no-deps --no-build --pull never --force-recreate missav-dlp-web`; `COMPOSE_UP_EXIT=0` and `PRODUCTION_DEPLOY=PASS` were reported directly by Teddy.
- **Current configuration and data safeguards:** All 15 original Compose input files were present and kept in the original order. Three required interpolation values were restored from the existing container environment/group (no values printed); current effective Compose image resolved to the old image and the candidate-rendered whole-project Compose differed solely in Downloader image. Immediately before cutover, original container identity, zero tasks/MP4 queue, disk allowance, three sidecar identities, current runtime environment/mount/port parity and no active Downloader FFmpeg were checked and passed. Recovery metadata and image-only old/new overrides were saved with root-only permissions at `/opt/missav-dlp-web/backups/dldws-p04-deploy-20261111-r4lyueow`; the old image was preserved.
- **Observed post-deployment result:** New container/image identity matched, host `127.0.0.1:58000/` returned HTTP 302, tasks/MP4 queue remained empty, Gluetun plus both Selkies IDs/running states were unchanged, and the Stage9 timer remained active. There was **no real new download**; production SpoofDPI child/listener and complete user-facing product behavior were **not separately tested** after this cutover. The known candidate image missing `org.opencontainers.image.revision` remains a provenance-label difference (the nine sampled source paths and ten executable image config fields had matched before deployment).
- **Limits / next decision:** `DOCKER_IMAGE_DEPLOY=PASS`, `HTTP=PASS`, `TASK_QUEUE=PASS`, `SIDECARS_UNCHANGED=PASS`, `STAGE9_TIMER=PASS`, `REAL_DOWNLOAD=NOT_RUN`, `SPOOFDPI_NEW_LISTENER=NOT_VERIFIED`, `ROLLBACK_EXECUTION=NOT_TESTED`; do not confuse these with end-to-end product PASS. Next: a targeted read-only post-deploy SpoofDPI/HTTP check; no automatic media test, cleanup, rebuild or other-service change.

## 2026-11-11 — DLSS-001 one-time canonical full Dockerfile BUILD=FAIL, original Downloader RESTORED (NO DEPLOY)

- **One approved source-pinned build attempt:** Teddy on CT108 ran the guarded one-time full unchanged Dockerfile from exact product commit `ed77adaf5e86adee3b87566273a42beb09da2202` / tree `02ba20ac3ba76be3a0432e2b25a96164c0e26e2b`, isolated 615-file context `/tmp/dlss001-fullsource-U9u4yMAa/context`, tag `dlss001-fullsource-buildonly:ed77ada-20261111`. Pinned original container `6fe1841f2b66b43a8016a9483b6e0017d2c23c12c3b48c692937e3eff83e634f` and image `sha256:99e9223b558ac048d650b4613479f4923eb4ec34f3c6489e59a0f5ae9a10f07c` were verified; tasks/MP4 queue 0, no competing build/FFmpeg observed, reserve plus 12 GiB passed. Only Downloader was gracefully stopped; one-attempt marker saved. No media or other-service mutations initiated.
- **Build terminal result:** BuildKit reached `RUN python teddy_downloader_admin_smoke.py` at stage 79/80; prior dependency/source manifest checks and Library/File Management UI smoke passed. `test_spoofdpi_diagnostics` failed at line 222 expecting `argv[0][0] == ["spoofdpi"]`, while canonical `teddy_spoofdpi.start_spoofdpi` intentionally invokes `["spoofdpi", "--no-tui"]` under the previously approved DLSPD-001 headless fix. `BUILD_EXIT=1`, `LOG_EXIT=0`, BuildKit latest record `bifpcxw3vd465elob7u4bg252` `Error`, candidate image tag ABSENT. This proves a stale test assertion for this failure; it is **not** a full image or product PASS. The single approved build attempt is consumed: no automatic or unapproved retry.
- **Manual recovery and postchecks:** Independent BuildKit history showed terminal `Error`; no Docker/buildx/buildctl/FFmpeg clients observed; shared filesystem ~42 GB free, Stage9 timer active/waiting. After those gates, the **same unchanged** stopped original container was explicitly started with `docker start`, and original container ID/image/status `running` passed. Python plus SpoofDPI processes present, in-container 127.0.0.1:8080 listener OPEN, task records 0 and MP4 queue 0, in-container web 127.0.0.1:5000 GET / returned HTTP 302. Docker mapping was verified `0.0.0.0:58000 -> 5000/tcp`; the earlier host `127.0.0.1:5000` refusal was an incorrect host-port probe, not evidence of web failure. Host `127.0.0.1:58000` GET / returned HTTP 302, `HOST_WEB_RESPONSE=PASS`. **OLD_RUNTIME_RESTORED=PASS; NEW_IMAGE_DEPLOY=NOT_RUN; DATA_DELETE=0**.
- **Next decision / scope:** Exact stale diagnostic test expectation may need a narrow test-only correction under the relevant approved workstream routing, followed by proportional offline test; any *new* Docker build needs another explicit Teddy GO. No production promotion, job retry, Docker prune, media/DB/NAS/Jellyfin, Writer, Stage9, Stage11 or unrelated UI change was approved or executed by this failed build/recovery. Record code/test/build/runtime evidence separately.

- **Shared DLDWS-001 build-only result:** This is a DLSS-001-governed one-time full-source build check of the already promoted canonical single-source code, not a new DLDWS product edit. Cross-workstream DLDWS-001 source/UI behavior is still unproven in a completed image.

## 2026-11-11 — DLDWS-001 canonical single-source full Dockerfile BUILD-ONLY authorized (NO BUILD/DEPLOY)

- **New separate user approval:** Teddy said `응 2번 승인` to one complete Dockerfile image build from exact `ssikgun/missav-dlp-web:teddy-subtitle-stage11` source commit `ed77adaf5e86adee3b87566273a42beb09da2202` (tree `02ba20ac3ba76be3a0432e2b25a96164c0e26e2b`), after the ten-path HTML single-source product promotion and read-only CT108 checks. This approval is **build-only**, not a second GitHub product edit or a new runtime UI/service promotion.
- **Cross-workstream gates:** The distinct, self-only DLSS-001 contract v1.0.3 governs its one-time controlled public dependency fetching, full-build memory/disk allowance and Downloader-only stop/confirmed-completion/manual old-container restart. All shared `DLDWS-001` contract v1.0.0/active-task requirements remain unchanged in both `downloader` and `discovery-writer-safety`; preserve the already accepted P08 UI, Stage9/Writer/Stage11 and all media data. No real download, DB/NAS/Jellyfin write, cache prune or destructive operation.
- **Status and decision:** The single-source GitHub tree and representative offline static checks are PASS; **full Dockerfile BUILD=NOT_RUN**, `DEPLOY=NOT_RUN`, runtime product PASS unknown. First verify isolated tracked-only checkout and exact source/contract, CT108 current work/builder idle, independent old-container restore, and 12 GiB temporary-build allowance plus unchanged configured reserve. If any gate fails, do not stop/build.
## DLDWS-001 P04 HTML — CANONICAL PRODUCT SOURCE PROMOTED (2026-11-11 12:40 KST)

- **Separate Teddy approval:** After the completed 10-path isolated HTML candidate and saved patch, Teddy said "승인해" to the proposed separate GitHub canonical **product-source promotion**. This consent covers the reviewed product-source diff only. No Docker image build, production container/service cutover, download/retry, Stage9/Jellyfin, NAS, database, cleanup or rollback-image mutation was authorized.
- **Fresh controlled preflight:** Repository `ssikgun/missav-dlp-web`, branch `teddy-subtitle-stage11`, parent GitHub HEAD `324cb3d9aa7cf8d58405e9c25a19b7bd5c003386` with tree `593bb56ee9dd5b5d76a5738b7c1bed25855f9f6a`. Root `AGENTS.md`, shared contract `1.0.1 / APPROVED`, Downloader and Discovery Writer Safety contracts `1.0.0 / APPROVED`, both selected `DLDWS-001 / IN_PROGRESS / REQUIRES_WORKSTREAMS=downloader,discovery-writer-safety` all confirmed. All 10 exact original GitHub product blobs matched the candidate's pinned source state; no head divergence or unexpected product changes.
- **Re-review:** Saved `dldws-p04-html-25acc.patch` SHA-256 `654cfe0d56e21aa9cb10f126dfb1f16ea638c2ec08bde776ab29a3cda84e96df` reproduced from the candidate `git diff`. Forward/reverse checks and `git diff --check` PASS. 6/6 legacy HTML patch parity, 6/6 exact-final HTML skip, original and final Docker asset handling, mobile/PWA verification, unknown-HTML fail-closed, P08 Library/Stage12 wiring and File Management Navigation smoke all rechecked offline PASS. No real Docker build.
- **Product promotion:** GitHub product commit `cbd0eb4a2a2ef05386c6598bee79a579d6fce6f5` is the fast-forward child of the exact parent; commit inspection confirmed exactly **10 product paths**: `M Dockerfile`, `M templates/index.html`, `D downloader_runtime_overlay/templates/index.html`, `M teddy_library_ui_smoke.py`, `M teddy_patch_index.py`, `M teddy_patch_logs.py`, `M teddy_patch_storage.py`, `M teddy_patch_routing.py`, `M teddy_patch_ytdlp_options.py`, `M teddy_patch_browser.py`. The 8 newly created Git blobs all matched isolated candidate hashes before the commit; the root HTML reused the previously verified final Overlay blob. The ref was advanced by guarded non-force fast-forward.
- **Remote readback:** Branch HEAD exactly `cbd0eb4a2a2ef05386c6598bee79a579d6fce6f5`; root HTML Git blob `f537f7c8d745c6473db24ffa893006ef90e8eaee`, SHA-256 `84609dc23a2c3583bd099a6a2f0ed7e2301bb7645321e087b73595cb88326563`; deleted Overlay HTML returned expected GitHub 404; Dockerfile and Library smoke blobs matched candidate; unchanged final source manifest Git blob `21f58e79fba8b4f66461616f157d8646ada89fc5`. No other product paths, contract, router, Stage9/11 or operating resources were changed in product commit.
- **Next decision and limits:** `HTML_SINGLE_SOURCE_CANONICAL=PASS`; `GITHUB_PRODUCT_PROMOTION=COMPLETE`; `DOCKER_BUILD=NOT_RUN`; `PRODUCTION_DEPLOY=NOT_RUN`; `PRODUCT_RUNTIME=UNKNOWN`. Separately plan and authorize an isolated Docker build after a fresh environmental and DLSS safety gate; then separate service-only cutover consent. GitHub source promotion is not a live-function PASS.

## DLDWS-001 P04 HTML — ISOLATED SINGLE-SOURCE CANDIDATE OFFLINE PASS (2026-11-11 12:34 KST)

- **User authorization and isolation:** Teddy explicitly replied "응 승인해" to the 10-product-path HTML isolated-candidate proposal after the prior exact-scope review. This approval covers an isolated source candidate and bounded offline checks only; GitHub canonical product-source promotion, real Docker image build, production deploy, job/DB/NAS/Jellyfin writes, service changes or cleanup are **not authorized** by this step.
- **Fresh source/governance preflight:** Repository `ssikgun/missav-dlp-web`, branch `teddy-subtitle-stage11`, GitHub parent HEAD `25acc30981f538dd6b41c522ae137af71c797682` and tree `1df88ca20bd5f9cc91a430ea12e29338520d39db`. Scratch cwd was not a Git repo; a fresh isolated candidate was used. Root `AGENTS.md`, common contract `1.0.1 / APPROVED`, both selected workstream contracts `1.0.0 / APPROVED`, both task records `DLDWS-001 / IN_PROGRESS / REQUIRES_WORKSTREAMS=downloader,discovery-writer-safety` confirmed. All 22 initial source/test fixture blobs matched GitHub exactly; later auxiliary test fixtures were scoped outside the product patch.
- **Exact isolated product diff (10 paths only):** `M templates/index.html` byte-copy of the former final Overlay; `D downloader_runtime_overlay/templates/index.html`; `M teddy_patch_index.py`, `M teddy_patch_logs.py`, `M teddy_patch_storage.py`, `M teddy_patch_routing.py`, `M teddy_patch_ytdlp_options.py`, `M teddy_patch_browser.py` with exact full HTML SHA-gated no-op for old-anchor replacements (`replace_between` included for index); `M Dockerfile` with exact-SHA bypass of duplicate CSS/JS injection, old-root branch unchanged; `M teddy_library_ui_smoke.py` with verified final root HTML fallback when Overlay absent and full SHA matches. No other product file, manifest or contract modified.
- **Candidate identification:** Root final HTML SHA-256 `84609dc23a2c3583bd099a6a2f0ed7e2301bb7645321e087b73595cb88326563` and Git blob `f537f7c8d745c6473db24ffa893006ef90e8eaee`, matching unchanged `dldws001-source-sha256.txt`. Saved offline patch `dldws-p04-html-25acc.patch`, SHA-256 `654cfe0d56e21aa9cb10f126dfb1f16ea638c2ec08bde776ab29a3cda84e96df`; saved file-hash evidence `dldws-p04-html-25acc-hashes.txt`. Candidate workspace `/workspace/scratch/856ce58465ee/dldws_html_candidate_25acc` is transient, not a GitHub promotion.
- **Bounded checks:** Existing old HTML went through all 6 legacy patch scripts: byte-for-byte parity 6/6. Final HTML passed exact-SHA bypass 6/6 and preserved its SHA. Docker CSS/JS injection shell syntax, legacy behavior parity, and final exact-SHA no-duplicate behavior PASS. Mobile idempotence PASS, PWA icon build and HTML retention PASS, unknown HTML anchor failure remains fail-closed PASS. P08 Library/Stage12 smoke PASS, File Management Navigation smoke PASS, Python compilation PASS, `git diff --check` PASS, candidate-index forward `git apply --cached --check` PASS, candidate-worktree reverse `git apply --reverse --check` PASS. These are isolated/offline tests; actual Docker build and production behavior remain untested.
- **State and next decision:** `HTML_ISOLATED_CANDIDATE=PASS`; `EXACT_PRODUCT_DIFF_PATHS=10`; `GITHUB_PRODUCT_SOURCE_CHANGED=NO`; `DOCKER_BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `RUNTIME_PRODUCT_PASS=UNKNOWN`. If Teddy wishes, do a separate exact-patch source-promotion review with fresh HEAD/contract checks before explicit approval to commit the ten product paths. A real image build and deploy are separate approvals; no Stage9, Stage11, DLSS or unrelated workstream changes.

## DLDWS-001 P04 HTML — READ-ONLY EXACT-SCOPE REVIEW (2026-11-11 12:21 KST)

- **Teddy continuation and workflow clarification:** "응 다음 작업.. 이제 코덱스가 작업 하는게 아니고 네가 직접 깃허브에서 확인 하고 수정 하는거야?" ChatGPT directly inspected GitHub on the named branch using the authorized repository connection; no external Codex work or product-source changes were run for this stage. This continuation authorizes the next **read-only** HTML duplicate dependency review, not an implementation candidate, canonical product promotion, Docker build or deployment.
- **Canonical identity and authority:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` HEAD `6af3f8966de3276b84adfc3fd00a4c3e2841aa16`; scratch cwd is not a Git repository. Common contract `1.0.1 / APPROVED`, Downloader and Discovery Writer Safety contracts `1.0.0 / APPROVED`, both `DLDWS-001 / IN_PROGRESS`. Stage9, Stage11, DLSS, and other operations remain outside this source-only review.
- **HTML duplication:** Root `templates/index.html` blob `1511b8c445f3215a3f70ca4fa439371b54fa6d20` (62,958 chars); final `downloader_runtime_overlay/templates/index.html` blob `f537f7c8d745c6473db24ffa893006ef90e8eaee` (81,656 chars), SHA-256 `84609dc23a2c3583bd099a6a2f0ed7e2301bb7645321e087b73595cb88326563` still pinned in the unchanged final source manifest. Final HTML contains browser, library, Stage12, routing, logs, yt-dlp, mobile and PWA markers.
- **Six strict HTML writers in Docker build:** `teddy_patch_index.py` (both `replace_once` and `replace_between`), `teddy_patch_logs.py`, `teddy_patch_storage.py`, `teddy_patch_routing.py`, `teddy_patch_ytdlp_options.py`, `teddy_patch_browser.py`. All write `templates/index.html` at module top level and expect legacy anchors or may duplicate inserted elements if used on the final HTML. Any conditional bypass must be **HTML-only and exact full-file SHA**, preserve old-root transformations and other script behavior.
- **Indirect/idempotent stages:** `teddy_patch_browser_runtime.py` invokes `teddy_patch_mobile.main()`; its HTML replacement logic checks if the new markers already exist, so no modification is presently indicated. `teddy_patch_pwa.py` already guards HTML head insertion when the PWA marker exists but **must still build and verify the 180px PNG icon** and existing manifest/vector icon files; it must not be wholesale skipped.
- **Two confirmed build blockers if the Overlay file were simply deleted:** (1) Dockerfile's unconditional final CSS/JS `sed` injection would duplicate existing `teddy-theme.css` and `teddy-reliability.js` references (each 1 -> 2 in a read-only string simulation); it needs a narrowly SHA-pinned skip for the already-final HTML, retaining legacy handling. (2) `teddy_library_ui_smoke.py` directly reads `downloader_runtime_overlay/templates/index.html` at line 170 **both before and after** the Docker Overlay copy; removing the file without adapting this smoke would fail. Preserve all P08 Library/Stage12 wiring assertions by checking the single root HTML when its full SHA is exact; preserve old-root/Overlay checks when the duplicate exists.
- **Potential isolated candidate, NOT YET APPROVED:** Up to **ten product paths**: `M templates/index.html` copied byte-for-byte from final Overlay; `D downloader_runtime_overlay/templates/index.html` in isolation only; `M` six strict HTML writer scripts above, `M Dockerfile` for the SHA-pinned injection condition, and `M teddy_library_ui_smoke.py` for source-path alignment. No `teddy_patch_mobile.py`, `teddy_patch_pwa.py`, `teddy_verify_build.py`, source manifest, or eleventh product path edit is currently justified. If another file or workstream authorization becomes essential, report `SCOPE_BLOCKED` and request Teddy's choice.
- **If separately approved:** Fresh canonical/contract preflight; exact candidate SHA, ten-path diff, six legacy-writer early-bypass verification and old-root parity, non-HTML side-effect preservation, PWA/mobile checks, Docker marker/injection checks and P08/Stage12 smoke alignment, AST and patch reverse/replay checks. Report PASS/FAIL/UNKNOWN; **full Docker build/runtime product quality remain UNKNOWN**. `HTML_STATIC_SCOPE=COMPLETE`; `HTML_ISOLATED_CANDIDATE=NOT_APPROVED`; `PRODUCT_SOURCE_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.


## DLDWS-001 P04 BOOTSTRAP — CANONICAL SOURCE PROMOTED (2026-11-11 12:15 KST)

- **Teddy's separate explicit approval:** "응 승인해" to promote the independently reviewed 14-path `teddy_bootstrap.py` patch to GitHub canonical product source only. No Docker build, deployment, runtime changes, production downloads or job/DB/NAS/Jellyfin writes approved.
- **Preflight:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` parent HEAD `7891e6e0beefbe75fafa987e0e0758ac19a21e91`. Common contract `1.0.1 / APPROVED`, Downloader and Discovery Writer Safety `1.0.0 / APPROVED`, both `DLDWS-001 / IN_PROGRESS`. All 16 relevant canonical source blobs exactly matched the saved isolated baseline; patch SHA-256 `505b3b3ac1b0928127485a800b33fd6bdc72801b4f0ce700e61e03f5fc94c05a` and `git apply`/reverse/scope checks reconfirmed.
- **Promoted canonical product commit:** `67c4b88ad3128aef0e568d7af99a1bc0f490bcd9`, guarded fast-forward from the exact parent HEAD. The GitHub commit was independently read back: **exactly 14 changed product paths**—`M teddy_bootstrap.py`, `D downloader_runtime_overlay/teddy_bootstrap.py`, `M` eleven agreed direct/indirect bootstrap patch-writer scripts, and `M Dockerfile` only for the narrow final-bootstrap storage/safety marker gate. Every one of 13 new GitHub blobs matched the local reviewed candidate SHA. No unrelated product file changed.
- **Post-promotion verification:** Branch HEAD matched the new commit. Root bootstrap Git blob `eb59f4494e29727c87543193bb3f0ebffa193b07`, previous final Overlay byte-equivalent SHA-256 `b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3`. Dockerfile blob `e440602d3921f51a2c0acc6dcac90a55fb05dc4c`; `teddy_verify_build.py` blob `a153e1637ec6a97fc5dc0aabde2b2974f9704615` and `dldws001-source-sha256.txt` blob `21f58e79fba8b4f66461616f157d8646ada89fc5` unchanged.
- **Boundaries and next step:** `BOOTSTRAP_SINGLE_SOURCE_CANONICAL=PASS`; `GITHUB_SOURCE_PROMOTION=COMPLETE`; `DOCKER_BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `PRODUCT_RUNTIME=UNKNOWN`. Resume B plan **one pair at a time**: next `templates/index.html` read-only dependency/scope review requires fresh intent and route verification; no implementation candidate or build assumed. The final Docker build and release remain separately authorized decisions with a fresh DLSS-001 safety preflight.


## DLDWS-001 P04 BOOTSTRAP — INDEPENDENT PATCH RE-REVIEW PASS (2026-11-11 12:09 KST)

- **Teddy's continuation:** "다음 단계" after the saved bootstrap isolated candidate. This authorizes **read-only independent patch verification**, not GitHub product-source promotion, image building or deployment.
- **Fresh canonical preflight:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` HEAD `787823467739e72fcf80150c8a8f0881eb46def8` (previous checkpoint docs-only). Common contract `1.0.1 / APPROVED`; Downloader and Discovery Writer Safety contracts `1.0.0 / APPROVED`; both `DLDWS-001 / IN_PROGRESS`. Scratch cwd is not a repository; isolated source baseline checked against 16 GitHub blobs on the exact branch, all 16 PASS.
- **Independent fresh replay:** Stored `dldws-p04-bootstrap-e8f3.patch` exact SHA-256 `505b3b3ac1b0928127485a800b33fd6bdc72801b4f0ce700e61e03f5fc94c05a`, replayed into a new, detached scratch-only worktree at `/workspace/scratch/856ce58465ee/dldws_bootstrap_replay_787823`. `git apply --check`, real isolated `git apply`, `git diff --check`, exact 14-path diff and `git diff --binary HEAD | sha256sum` all PASS (byte-identical to the saved patch). Root final bootstrap SHA-256 remains `b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3`.
- **Independent source review:** Exact 11 writer edits are SHA-specific bootstrap recognition; existing entrypoint guards and nonbootstrap effects preserved. Dockerfile change is limited to accepting the old storage marker or the exact-final-SHA plus storage/safety marker. Re-run of bounded offline smoke PASS: 17/17 bootstrap markers, AST, 11 helpers, eight wrong-SHA fail-closed checks, representative old-root anchor transform, indirect proxy JS, indirect mobile call. Full Docker patch-chain and actual product behavior remain untested.
- **Next required user decision:** The isolated 14-path patch is suitable for a **separately approved GitHub product-source-only promotion**, subject to a fresh branch lease/identical-file check at execution. **No product-source promotion is authorized by this continuation.** `BOOTSTRAP_INDEPENDENT_REVIEW=PASS`; `CANONICAL_PRODUCT_SOURCE_CHANGED=NO`; `DOCKER_BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `PRODUCT_RUNTIME=UNKNOWN`.


## DLDWS-001 P04 BOOTSTRAP — ISOLATED CANDIDATE OFFLINE PASS (2026-11-11 12:05 KST)

- **Explicit Teddy approval:** "응 승인해" for the previously specified at-most-14-product-path fresh isolated `teddy_bootstrap.py` candidate and bounded offline validation only. It does not approve GitHub product-source promotion, a Docker build, service deployment, production downloads, job/DB/NAS/Jellyfin writes, or other workstreams.
- **Canonical preflight:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` HEAD `e8f3f91cf3ea9574f7ab2adc4bd721e2e7e44595`; common `1.0.1 / APPROVED`, Downloader and Discovery Writer Safety `1.0.0 / APPROVED`, both `DLDWS-001 / IN_PROGRESS`. Scratch cwd was not a Git checkout; a fresh isolated scratch Git baseline was assembled from exactly matching GitHub file blobs.
- **Exactly 14 isolated changed paths:** `M teddy_bootstrap.py`, `D downloader_runtime_overlay/teddy_bootstrap.py`; `M` eleven identified direct/indirect bootstrap-writing scripts (`teddy_patch_vpn_health.py`, `teddy_patch_proxy_speed.py`, `teddy_patch_task_claim_remux.py`, `teddy_patch_proxy_singleflight.py`, `teddy_patch_proxy_learning.py`, `teddy_patch_proxy_engine_recovery.py`, `teddy_patch_hls_transport_bridge.py`, `teddy_patch_split_storage.py`, `teddy_patch_browser_runtime.py`, `teddy_patch_auth.py`, `teddy_patch_downloader_admin.py`); `M Dockerfile` only for a narrow old-storage vs exact-final-SHA-and-storage/safety marker check. No fifteenth path changed.
- **Exact source:** Candidate root bootstrap equals prior final Overlay byte-for-byte: SHA-256 `b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3`. The final source SHA manifest and `teddy_verify_build.py` were not changed. All 17 runtime bootstrap markers found, AST parsing PASS.
- **Bounded synthetic/offline results:** Eight helper SHA guards on final bootstrap PASS; three special bootstrap-only paths (split-storage, HLS bridge, module-top-level admin) PASS; wrong-SHA fail-closed 8/8; one original-root VPN patch still performs its old-anchor change; indirect `teddy_patch_proxy_singleflight.main()` still updates `templates/teddy-network.js`, and `teddy_patch_browser_runtime.main()` still calls `teddy_patch_mobile.main()` (isolated stub). `git diff --check`, `git apply --cached --check` and `git apply --reverse --check` all PASS. Existing entrypoint guard preserved.
- **Saved review artifacts:** `dldws-p04-bootstrap-e8f3.patch` SHA-256 `505b3b3ac1b0928127485a800b33fd6bdc72801b4f0ce700e61e03f5fc94c05a` and `dldws-p04-bootstrap-e8f3-hashes.txt` (both preserved for the next chat). Scratch-only candidate: `/workspace/scratch/856ce58465ee/dldws_bootstrap_candidate_e8f3`; offline smoke `/workspace/scratch/856ce58465ee/dldws_bootstrap_offline_smoke_e8f3.py`.
- **Evidence boundary and next gate:** These are isolated source/limited synthetic checks, **not** a complete Docker patch-chain, image build, running Downloader, Writer socket or product-quality test. `BOOTSTRAP_ISOLATED_CANDIDATE=PASS`; `CANONICAL_PRODUCT_SOURCE_CHANGED=NO`; `DOCKER_BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `PRODUCT_RUNTIME=UNKNOWN`. Next step is independent exact-patch review and **separate Teddy authorization for canonical product-source promotion**; defer Docker build until remaining dedup choices and fresh DLSS-001 build-safety approval/preflight.


## DLDWS-001 P04 BOOTSTRAP — READ-ONLY EXACT-SCOPE REVIEW (2026-11-11 11:53 KST)

- **Teddy continuation:** "응 다음 작업 진행하자" following the completed entrypoint single-source promotion. This authorizes the next one-pair-at-a-time **read-only** scope review of `teddy_bootstrap.py`; it is not approval to edit product source, create an implementation candidate, build, deploy or change jobs/data.
- **Canonical verification:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` HEAD `f1b0b34ed42c551ba0b390552b80f41840444e25`, common `1.0.1 / APPROVED`, Downloader and Discovery Writer Safety contracts both `1.0.0 / APPROVED`, both `DLDWS-001 / IN_PROGRESS`. Scratch cwd is not the project Git checkout, so files were independently fetched from the named branch; no protected worktree was modified. Stage11, Stage9, DLSS and other workstreams remain outside this source-only review.
- **Current duplicate source:** root `teddy_bootstrap.py` Git blob `b40b67055064fa73621a7a754f455b3d4ccf4f75`, 11,636 characters / SHA-256 `2614ae12cee6b48ee56a46bf12b02527de25a8f1446344f0ec0829d955125cb4`; final `downloader_runtime_overlay/teddy_bootstrap.py` Git blob `eb59f4494e29727c87543193bb3f0ebffa193b07`, 18,352 characters / SHA-256 `b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3`. Final SHA is unchanged in `dldws001-source-sha256.txt`. Both copies pass offline Python AST parsing.
- **Direct Docker patch writers (ten):** `teddy_patch_vpn_health.py`, `teddy_patch_proxy_speed.py`, `teddy_patch_task_claim_remux.py`, `teddy_patch_proxy_learning.py`, `teddy_patch_proxy_engine_recovery.py`, `teddy_patch_hls_transport_bridge.py`, `teddy_patch_split_storage.py`, `teddy_patch_browser_runtime.py`, `teddy_patch_auth.py`, `teddy_patch_downloader_admin.py`. **One additional indirect writer:** `teddy_patch_proxy_singleflight.py`, whose `main()` is invoked from `teddy_patch_task_claim_remux.py`. `teddy_patch_browser_runtime.py` also calls `teddy_patch_mobile.main()`, which changes `templates/index.html`, not bootstrap; both indirect side effects must remain intact. Several direct writers also modify entrypoint, VPN/network, proxy pool, routing patch, JS and browser files; do not skip those effects wholesale.
- **Build checks:** Existing `teddy_verify_build.py runtime` lists 17 bootstrap source markers and all 17 are present in the final Overlay, so no verifier edit is currently indicated. Dockerfile's explicit bridge signature, exact three bridge kwargs, auth/browser install and Final directory markers are present in the Overlay. However its line-162 intermediate grep expects `error_kind') == 'storage'`; the final Overlay instead uses `result.get('error_kind') in ('storage', 'safety')`. Thus **merely swapping root/Overlay files would fail the unchanged build gate**. Dockerfile's earlier `ensure_ready(...15)` to `...35` sed would be a no-op on the final root; this is a read-only observation, not a tested full patch-chain.
- **Conditional minimal candidate design, NOT YET APPROVED:** Up to **fourteen product path changes** in a fresh isolated copy: `M teddy_bootstrap.py` (byte-identical to the current final Overlay); `D downloader_runtime_overlay/teddy_bootstrap.py` (isolation only); `M` the 11 direct/indirect bootstrap writer scripts, each with a narrowly scoped **full-file exact-final-SHA recognition only for bootstrap** and preservation of non-bootstrap transformations / old-root handling; `M Dockerfile` for a narrowly scoped valid final-bootstrap storage/safety marker check while preserving all other gate checks. No `teddy_verify_build.py`, final source manifest, tests or fifteenth product path edit is currently justified. Stop `SCOPE_BLOCKED` if further edits become essential.
- **Acceptance for separate Teddy approval:** Fresh canonical identity and paired task preflight; exactly approved diff, unchanged manifest/Docker ordering except authorized check; final-root SHA; all 11 bootstrap modifications skipped only at the verified full SHA while all other direct/indirect effects remain equivalent in representative synthetic copies; old-root patch behavior unchanged; 17 runtime markers and explicit Docker gates; AST, reversible diff and SHA manifest. Report PASS/FAIL/UNKNOWN. **No actual Docker build or production service/data operations** until later separately approved actions. `BOOTSTRAP_STATIC_SCOPE=COMPLETE`; `BOOTSTRAP_ISOLATED_CANDIDATE=NOT_APPROVED`; `PRODUCT_SOURCE_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.


## DLDWS-001 P04 ENTRYPOINT — GITHUB SOURCE PROMOTED (2026-11-11 11:45 KST)

- **Teddy's separate conditional approval:** "응 다음. 문제 없으면 정본 소스 반영도 승인 할께." The previously saved exact ten-path isolated patch was rechecked and passed scoped offline review; this authorizes promotion to canonical GitHub **source only**. It does not authorize Docker build, service rollout, downloads, jobs/DB/NAS/Jellyfin operations or any other workstream.
- **Independent re-review:** Actual canonical `teddy-subtitle-stage11` HEAD was `412d29bfda6275bde0de78b34c9887ab67c14c85` (prior docs-only checkpoint); all product source blobs matched the candidate baseline `c3d34daf99262aaa49f9a2f2b1cff15c1afb143a`. Exact patch SHA-256 `103cbc0719cc9a80f69f3adc8e33bc2fe58f5fb7010d4214092205c53222e8e8`, `git apply --check`, `git apply --reverse --check`, fresh replay bytes and the bounded synthetic seven-guard/old-root/fail-closed verification all passed. Additionally, the real `teddy_patch_vpn_health.py` was run on independent original vs promoted-entrypoint synthetic copies, and its non-entrypoint `teddy_bootstrap.py` and `teddy_network.py` outputs were byte-identical; final root stayed SHA-256 `73323613cac0be7c67810989a62b13cae691a554a797b1e5e2dc7ab116cc750f`. These are **offline review facts**, not Docker or product acceptance.
- **Canonical promotion commit:** `76cc0f3502fffb7a10061396c36d503743303489` on `ssikgun/missav-dlp-web:teddy-subtitle-stage11`, fast-forward guarded from `412d29bfda6275bde0de78b34c9887ab67c14c85`. GitHub commit readback confirmed exactly ten changed product paths: `M teddy_entrypoint.py`; `D downloader_runtime_overlay/teddy_entrypoint.py`; `M` seven approved entrypoint patch scripts; and `M teddy_verify_build.py`. The new root Git blob is `ee3b0118b5d405c8e4e11c35c1ed81180a623562`, identical to the prior effective Overlay. The duplicate Overlay path is absent. Every promoted patch-script/verifier blob matched the locally reviewed candidate.
- **Boundaries preserved:** `Dockerfile` blob `52621b2cc7d6312038e3532ac30104737c7497ae` unchanged; final source SHA manifest blob `21f58e79fba8b4f66461616f157d8646ada89fc5` unchanged; all other product paths untouched by this promotion. No runtime image/service, running downloads, disk data, Writer sockets, Stage9/11/12 or DLSS safeguards were changed. `ENTRYPOINT_SINGLE_SOURCE_CANONICAL=PASS`; `GITHUB_SOURCE_PROMOTION=COMPLETE`; `DOCKER_BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `PRODUCT_RUNTIME=UNKNOWN`.
- **Next user decision:** Continue the one-pair-at-a-time B plan with **read-only** investigation of the still-duplicated `teddy_bootstrap.py` and `templates/index.html`, starting with precise dependency/scope review before asking for a new isolated-candidate approval. Do not repeat entrypoint promotion or start the deferred batch Docker build without fresh separate authorization and DLSS-001 resource-safety preflight.


## DLDWS-001 P04 ENTRYPOINT — ISOLATED CANDIDATE OFFLINE PASS (2026-11-11 11:36 KST)

- **New Teddy approval:** Teddy replied "응 승인할께" to the exact at-most-ten-path `teddy_entrypoint.py` isolated implementation/offline validation proposal. This authorizes only the fresh isolated candidate and bounded tests; it does **not** approve GitHub product-code promotion, Docker build, deployed-service changes, downloads, NAS/DB/Jellyfin writes or other workstreams.
- **Canonical preflight:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` SHA `c3d34daf99262aaa49f9a2f2b1cff15c1afb143a`; common contract `1.0.1 / APPROVED`, both Downloader and Discovery Writer Safety contracts `1.0.0 / APPROVED`, both `DLDWS-001 / IN_PROGRESS`. Current scratch cwd was not a Git worktree; source files were fetched individually from that exact branch and every reproduced baseline Git blob matched.
- **Exactly ten isolated candidate paths:** `M teddy_entrypoint.py`, `D downloader_runtime_overlay/teddy_entrypoint.py`, `M` seven approved direct-entrypoint patch scripts (`teddy_patch_vpn_health.py`, `teddy_patch_task_claim_remux.py`, `teddy_patch_proxy_learning.py`, `teddy_patch_extraction_pause.py`, `teddy_patch_hls_transport.py`, `teddy_patch_hls_pool_clients.py`, `teddy_patch_split_storage.py`), and `M teddy_verify_build.py`. The candidate root is byte-identical to the previous final Overlay, SHA-256 `73323613cac0be7c67810989a62b13cae691a554a797b1e5e2dc7ab116cc750f`; the Overlay deletion exists **only in the isolated candidate**. Dockerfile and `downloader_runtime_overlay/dldws001-source-sha256.txt` remain unchanged.
- **Preservation approach and bounded results:** All seven patch scripts bypass **only** the ENTRYPOINT transformation when its entire SHA-256 equals the verified final source; any shared helper still performs its other bootstrap/network/proxy/app changes. The pre-existing final-app pause exception remains. `teddy_verify_build.py runtime` exempts only `remux-output.mp4` and `os.replace(remux_tmp, out_path)` for that exact entrypoint SHA; all other checks, old-root handling and fail-closed behavior remain. `SCOPE_EXACTLY_TEN=PASS`; `PYTHON_AST=PASS`; `GIT_DIFF_CHECK=PASS`; `GIT_APPLY_CACHED_CHECK=PASS`; `GIT_APPLY_REVERSE_CHECK=PASS`; synthetic old-root and non-entrypoint helper parity `PASS`; exact-final entrypoint bypass `PASS`; verifier valid/modified hash conditions `PASS`.
- **Review artifacts (saved for next chat):** `dldws-p04-entrypoint-c3d34.patch` SHA-256 `103cbc0719cc9a80f69f3adc8e33bc2fe58f5fb7010d4214092205c53222e8e8`; `dldws-p04-entrypoint-c3d34-hashes.txt` includes all candidate hashes and scope evidence. Scratch-only candidate: `/workspace/scratch/856ce58465ee/dldws_entrypoint_candidate_c3d34`; reusable offline smoke script: `/workspace/scratch/856ce58465ee/dldws_entrypoint_offline_smoke_c3d34.py`.
- **Unverified limits / next gate:** This is a bounded isolated structural/synthetic PASS, **not** a complete Docker patch-chain or runtime/product PASS. `DOCKER_BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`, `PRODUCTION_CHANGED=NO`, `CANONICAL_PRODUCT_SOURCE_CHANGED=NO`. Next: independent review of exact uploaded patch/hashes and separate Teddy approval before any GitHub product-source promotion; one separately approved Docker build only after remaining dedup decisions and fresh DLSS-001 resource preflight.


## DLDWS-001 P04 ENTRYPOINT — READ-ONLY EXACT-SCOPE DESIGN (2026-11-11 11:21:47 KST)

- **Teddy's B choice:** Teddy chose to continue deduplication **one pair at a time**, starting with `teddy_entrypoint.py`, following the explicit prior proposal for read-only design/precise file-scope analysis before a separate isolated implementation approval. This message **does not** authorize implementation, source promotion, build, deployment or download operations.
- **Canonical preflight:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` at `c9673e1044b58f6a7abcdaf914f3e7939d956cf3`. Common contract `1.0.1 / APPROVED`, paired Downloader and Discovery Writer Safety contracts `1.0.0 / APPROVED`, both `DLDWS-001 / IN_PROGRESS`. Relevant Dockerfile, seven patch scripts, root/Overlay entrypoint, verifier and final SHA manifest independently fetched from this branch; previously recorded P04 app promotion remains intact.
- **Source identity:** Root `teddy_entrypoint.py` remains `13,648` characters (Git blob `3f8ff47c70572d55f854b2b751163b9535a0fc03`); effective final Overlay is `27,908` characters (Git blob `ee3b0118b5d405c8e4e11c35c1ed81180a623562`) with SHA-256 `73323613cac0be7c67810989a62b13cae691a554a797b1e5e2dc7ab116cc750f`, matching unchanged `dldws001-source-sha256.txt`.
- **Exactly identified direct writer scripts (seven):** `teddy_patch_vpn_health.py`, `teddy_patch_task_claim_remux.py`, `teddy_patch_proxy_learning.py`, `teddy_patch_extraction_pause.py`, `teddy_patch_hls_transport.py`, `teddy_patch_hls_pool_clients.py`, `teddy_patch_split_storage.py`. Several also change bootstrap/network/proxy/routing/JS/app; proposed entrypoint-only exact-final-SHA bypass must **not** skip their other transformations. HLS transport and pool-size scripts are entrypoint-only. Dockerfile patch ordering and non-entrypoint effects must remain unchanged.
- **Intermediate verifier blocker:** `teddy_verify_build.py runtime` requires 23 entrypoint markers; the exact current final Overlay satisfies 21 and lacks only `remux-output.mp4` and `os.replace(remux_tmp, out_path)`. These represent old intermediate source requirements, **not a confirmed final-runtime defect**. A proposed scoped verifier branch may accept the *entire exact known final entrypoint SHA-256* in place of those two old markers while keeping other checks, existing old-root behavior, final manifest validation and fail-closed behavior intact. No broad suppression/weakening is approved.
- **Conditional candidate design, not yet authorized:** At most ten path changes in a **fresh isolated copy only**: `M teddy_entrypoint.py` (byte-identical to previous final Overlay), `D downloader_runtime_overlay/teddy_entrypoint.py` (duplicate repository source only), `M` the seven scripts above (only exact verified entrypoint already-applied recognition), and `M teddy_verify_build.py` (narrow exact-hash intermediate marker exception). Preserve app pause/restart, task identity and resumability, HLS scheduling/transport, globally one-at-a-time MP4 remux, storage/ENOSPC/no-overwrite, auth/worker startup, multi-target patch effects. Do not change Dockerfile, final SHA manifest, tests or an eleventh product path. If needed, stop `SCOPE_BLOCKED` for Teddy.
- **Future bounded acceptance if separately approved:** Exact GitHub HEAD and contract preflight; only permitted diff; source/manifest byte identity; all seven patch entrypoint halves skipped only on exact SHA while non-entrypoint halves remain equivalent in representative offline copies; old-root patch handling preserved; source-marker/verifier conditional checks, Python syntax, lightweight static/synthetic smoke, reverse patch and SHA manifest. Report PASS/FAIL/UNKNOWN and produce patch+hash list for review; no canonical promotion, Docker build, service, job, DB, NAS, Jellyfin, Stage9/11/12 or other external write.
- **Decision state:** `ENTRYPOINT_P04_DESIGN=READ_ONLY_COMPLETE`; `ENTRYPOINT_ISOLATED_CANDIDATE=NOT_APPROVED`; `PRODUCT_SOURCE_CHANGED=NO`, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`. **Next Teddy approval** is whether to authorize exactly this at-most-ten-path isolated/offline candidate, separately from later source promotion.

## DLDWS-001 P04 REMAINING THREE PAIRS — READ-ONLY RISK REVIEW (2026-11-11 11:10:05 KST)

- **Canonical authority:** `ssikgun/missav-dlp-web:teddy-subtitle-stage11` HEAD `dfc252faaeec3fb494f090b5e635dcc9f98181a0`; common contract `1.0.1 / APPROVED`, Downloader and Discovery Writer Safety contracts `1.0.0 / APPROVED`, both `DLDWS-001 / IN_PROGRESS`. This is the already-approved **read-only** duplicate feasibility analysis, not approval for another implementation candidate.
- **Remaining pairs, confirmed distinct:** `teddy_bootstrap.py` root/Overlay `11,636/18,352` characters, `teddy_entrypoint.py` `13,648/27,908`, `templates/index.html` `62,958/81,656`. Final Overlay SHA-256 remains exactly manifest-pinned: bootstrap `b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3`, entrypoint `73323613cac0be7c67810989a62b13cae691a554a797b1e5e2dc7ab116cc750f`, HTML `84609dc23a2c3583bd099a6a2f0ed7e2301bb7645321e087b73595cb88326563`.
- **Dockerfile dependency count:** Ten direct `teddy_patch_*.py` writers target bootstrap plus one direct `sed` for `ensure_ready`; seven writers target entrypoint; seven target HTML plus Dockerfile's CSS/JS `sed` injection. Counts are direct static targets, not complete runtime equivalence.
- **Entrypoint blocker:** Existing `teddy_verify_build.py runtime` has 23 entrypoint source markers; prior final Overlay contains 21 and **lacks** `remux-output.mp4` and `os.replace(remux_tmp, out_path)`, so simply promoting final Overlay to root and skipping its seven patches does **not** pass the unchanged intermediate verifier. At least five inspected literal old entrypoint patch anchors are absent from final Overlay. Further candidate could require conditional skip logic in seven scripts **plus** scoped verifier changes (around ten product paths total), while preserving all non-entrypoint effects and HLS/MP4/recovery semantics. **No such implementation is currently authorized.**
- **Bootstrap risk:** Final Overlay satisfies all 17 checked runtime bootstrap source markers, but ten patch scripts target it; for example, the existing auth import insertion anchor still matches even though the auth import is already present, risking duplicate insertion. Conditional handling would need to preserve other targets in multi-file scripts. No two-path safe removal demonstrated.
- **HTML risk:** Final Overlay satisfies all 31 checked `teddy_verify_build.py final` HTML markers and already contains the twelve expected CSS/JS asset references once; existing unconditional Dockerfile head/body `sed` would insert duplicates if final HTML became root before patches. Seven scripts also target HTML, and PWA injection script creates other assets. Requires careful patch/Dockerfile handling, not a simple source deletion.
- **Outcome/decision:** `STATIC_FEASIBILITY=COMPLETE_WITH_COMPLEXITY`; no remaining minimal 2–3-path single-source candidate is established. **Recommended trade-off for Teddy to decide:** hold these high-dependency pairs and plan the separately approved single batch Docker build after fresh DLSS-001 preflight, or explicitly authorize a broader *isolated/offline-only* candidate (entrypoint is the smallest by direct patch count but has the verifier blocker and high download-data impact). Neither branch is implied as approved. No source edits, build, deployment, NAS/DB/jobs/Jellyfin or live state mutations. `PRODUCT_SOURCE_CHANGED=NO`, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`.

## DLDWS-001 P04 APP SINGLE-SOURCE — PRODUCT SOURCE PROMOTED (2026-11-11 10:45:30 KST)

- **Teddy's explicit approval:** "승인해" in response to the exact, independently reviewed **three-path** GitHub product-source promotion. Promotion only; no authorization for Docker image build, runtime replacement, downloads, NAS/DB/Jellyfin or other product changes.
- **Canonical GitHub promotion:** On `ssikgun/missav-dlp-web:teddy-subtitle-stage11`, parent/documented HEAD `0a8ee985bd51488e8e0b08af5b6edccc9d8525f6` fast-forwarded to `a30d8c8427dbff79a5fd836e6c1b2ddf9f885414`. Remote commit inspection verified **exactly three product paths**: `M app.py`, `D downloader_runtime_overlay/app.py` (redundant repository source only), `M teddy_patch_extraction_pause.py`. No other product or documentation paths in this product commit.
- **Independent remote readback:** Branch HEAD equals `a30d8c8427dbff79a5fd836e6c1b2ddf9f885414`. New root `app.py` Git blob `58f50c6718454011b51ff18ad6dc714633989bd0` equals the previous effective Overlay blob; its content SHA-256 `fcbb1c4ed555825f63db82c8663ac69ecfecadfbb3b06d3e4ea83694642f4b69` remains manifest-pinned. Old Overlay `app.py` returns 404; extraction-pause patch blob `cdf07f56f7a11d6e3a252a405537b2e37d20a4e6` has SHA-256 `6c52ec5be2a370920e4799048e61161964592cd6fdf6e27860be08e215d8ae4f`. Dockerfile blob `52621b2cc7d6312038e3532ac30104737c7497ae` and final SHA manifest blob `21f58e79fba8b4f66461616f157d8646ada89fc5` unchanged.
- **Validation boundary:** Prior uploaded patch SHA-256 `4f874a6d66aee3644d21c65b5b5a5c5b2c202331cb02177f51c4d807708df54c` independently verified; isolated patch replay, candidate SHA, Python AST/runtime app markers, and synthetic `teddy_entrypoint.py` transformation equivalence PASS. This is a **source-promotion PASS**, not complete Docker patch-chain/image, real pause/resume, NAS or production PASS. `P04_APP_SOURCE_PROMOTION=COMPLETE`; `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`, `PRODUCTION_CHANGED=NO` for this promotion.
- **Next scope gate:** Other root/Overlay pairs (`teddy_bootstrap.py`, `teddy_entrypoint.py`, `templates/index.html`) are not changed/approved for promotion by this action. Teddy prefers deduplication completion first, then a single separately approved image build after fresh DLSS-001 preflight. Any operational rollout requires independent approval.

## DLDWS-001 P04 APP PATCH — INDEPENDENT OFFLINE REVIEW PASS (2026-11-11 10:33:19 KST)

- **Source and authorization:** Exact canonical `ssikgun/missav-dlp-web:teddy-subtitle-stage11` at `9ec1e0fea49a68eefd437ca42ebc1a555c08f1e2`. Common `1.0.1 / APPROVED`; Downloader and Discovery Writer Safety `1.0.0 / APPROVED`; both `DLDWS-001 / IN_PROGRESS`. Previously authorized isolated three-path app candidate only; this checkpoint records independent review, **not** product-source promotion.
- **Uploaded artifacts independently verified:** `dldws-p04-app-9ec.patch` SHA-256 `4f874a6d66aee3644d21c65b5b5a5c5b2c202331cb02177f51c4d807708df54c`; `dldws-p04-app-9ec-hashes.txt` matched its `PATCH_SHA256` and canonical source baselines (`app.py` `123b27dc393fafa3dd980d047e9bf1436e97a52f7cc1e6f56336ecc12c47dbf3`, Overlay app `fcbb1c4ed555825f63db82c8663ac69ecfecadfbb3b06d3e4ea83694642f4b69`, extraction patch `56f2879a68ee77b6eceba2a93fa24c0f52862b78ea72364452b23915c7c5e7e1`).
- **Exact scoped patch replay in transient scratch:** `git apply --check` PASS on three canonical baseline files, precisely `M app.py`, `D downloader_runtime_overlay/app.py`, `M teddy_patch_extraction_pause.py`; no extra product path. Reverse-patch check PASS. Candidate root `app.py` SHA-256 `fcbb1c4ed555825f63db82c8663ac69ecfecadfbb3b06d3e4ea83694642f4b69`, **byte-identical** to old final Overlay app; duplicate absent. Modified extraction patch SHA-256 `6c52ec5be2a370920e4799048e61161964592cd6fdf6e27860be08e215d8ae4f`. Dockerfile and `dldws001-source-sha256.txt` untouched, final manifest's app SHA consistent.
- **Pause preservation:** New `replace_once` bypass applies to `app.py` only when its **whole file** SHA-256 equals the exact previous final app; entrypoint path is still transformed. Existing and candidate scripts both executed on isolated synthetic canonical-root/entrypoint copies: both PASS, resulting `teddy_entrypoint.py` byte-identical SHA-256 `8d1fd9188e0410e1abe79ec9a37cf5d4b91d6770799cc9d3a4b6b3b0c7203452`; candidate app unchanged. Python AST and relevant runtime app markers PASS. Read-only scan of seven Dockerfile scripts preceding extraction pause found no `app.py` target writes.
- **Limits / safety:** This proves patch identity, limited offline syntax/markers, and one synthetic pause-entrypoint equivalence; **not** the complete Docker patch-chain or image build, real resume/retry, NAS/DB/Jellyfin, runtime services, Stage9/11/12 or production safety. No protected worktree or deployed source touched. `PRODUCT_CANONICAL_CHANGED=NO` for this candidate, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`. Reported Codex 09:54:53 KST results are consistent but independent product/runtime PASS is not claimed.
- **Next Teddy decision:** Review/approve exact three-path GitHub **product-source promotion** separately, or hold; this approved isolated candidate does not authorize that push, any image build or production rollout. Keep Teddy's one-build-after-approved-dedup preference; perform fresh DLSS-001 preflight before any separately approved batch build.

## DLDWS-001 P04 APP SINGLE-SOURCE ISOLATED CANDIDATE — TEDDY APPROVED (2026-11-11 09:38:44 KST)

- **Approval:** Teddy replied "응 진행해" to the explicit follow-up request for the conditional **up to three-file isolated offline** `app.py` candidate. The verified source at approval was `ssikgun/missav-dlp-web:teddy-subtitle-stage11` HEAD `f47080d8846d7c1d67915606b043908b21de6d3f`, common contract 1.0.1 APPROVED, paired contracts 1.0.0 APPROVED and `DLDWS-001 / IN_PROGRESS` in **both** workstreams. This is *not* approval to promote product source, build an image or change operating services.
- **Allowed isolated candidate paths only:** `app.py` (copy previous effective `downloader_runtime_overlay/app.py` byte-for-byte); `downloader_runtime_overlay/app.py` (delete duplicate **inside isolated candidate only**); `teddy_patch_extraction_pause.py` (only the minimum conditional recognition of an exactly verified already-patched `app.py`). Preserve original runtime direct-execution guard, persisted retry/fresh retry, worker startup, MP4/safety connection, and extraction pause/restart recovery. Ensure the same extraction-pause patch still mutates `teddy_entrypoint.py` exactly as before; the proposal is **not** permission to remove/skip its entrypoint half or modify entrypoint source. Existing final app SHA manifest entry: `fcbb1c4ed555825f63db82c8663ac69ecfecadfbb3b06d3e4ea83694642f4b69`.
- **Execution steps authorized in a new clean isolated copy:** inspect source/patch/manifest and all old/new patch anchor cases; fail closed if exact final-app identity and behavior-preservation are not demonstrable. Create bounded reversible diff limited to the three paths above; syntax/import and lightweight offline synthetic checks; verify the extraction patch operates on candidate app as 'already applied' *only under exact evidence* while retaining existing `teddy_entrypoint.py` transformation; verify `teddy_verify_build.py` runtime/final relevant source-marker contracts, final expected SHA, and any small existing relevant smoke that safely runs without external writes. Summarize PASS/FAIL/UNKNOWN, produce patch plus SHA manifest, and stop for ChatGPT/Teddy review.
- **Prohibited:** no modifications to Dockerfile, `dldws001-source-sha256.txt`, tests, entrypoint or any fourth product path without separate explicit approval; no changes to deployed containers, NAS, downloads/jobs, DB, Jellyfin, Stage9/11/12, Writer socket, DLSS safety, prior protected dirty worktree, image build or GitHub product-source promotion. If a wider refactor/build is necessary, report `SCOPE_BLOCKED` and stop.
- **Build policy:** Teddy chose to postpone Docker image build until separately approved deduplication work is complete; use bounded offline checks per candidate and a fresh DLSS-001 preflight immediately before any separately approved batch build. `P04_APP_CANDIDATE=APPROVED_ISOLATED_ONLY`, `PRODUCT_CANONICAL_CHANGED=NO` for this authorization, `PRODUCTION_CHANGED=NO`, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`. **Next user decision** after candidate evidence: whether to promote exact reviewed product diff (separate approval).

## DLDWS-001 P04 SECOND DUPLICATE CANDIDATE — STATIC REVIEW ONLY (2026-11-11 09:33:26 KST)

- **Source and authority:** GitHub `ssikgun/missav-dlp-web:teddy-subtitle-stage11` verified at `b42c17806aaf57222c7e19033ca71dbf7e0928c7`; approved common contract 1.0.1, paired Downloader and Discovery Writer Safety contracts 1.0.0, both `DLDWS-001 / IN_PROGRESS`. Current user request continues the **read-only next-candidate review**, **not** authorization to implement, delete source, build or deploy.
- **Four pairs still present:** root/Overlay `app.py` (26,953/45,813 source characters), `teddy_bootstrap.py` (11,636/18,352), `teddy_entrypoint.py` (13,648/27,908), `templates/index.html` (62,958/81,656). The Dockerfile directly runs 22 patch scripts; first-pass direct writes target app in one patch, bootstrap in multiple (~10), entrypoint in multiple (~6), HTML in multiple (~7) plus direct CSS/JS `sed`. Presence/size alone is not runtime equivalence.
- **Proposed second candidate only:** `app.py` is the least *directly patched* remaining pair, but is **not safe as a two-file replacement**. `teddy_patch_extraction_pause.py` requires one exact old app recovery anchor; it occurs once in the old root, **zero times in the existing final Overlay**, so copying final Overlay over root before patching would stop the Docker build. The same patch also changes `teddy_entrypoint.py` (must not silently skip that part). The final app has additional fresh-retry persistence, worker startup, MP4/safety integration and direct-launch guard to preserve.
- **Conditional minimum scope to review separately before approval:** `M app.py` (copy prior effective Overlay bytes), `D downloader_runtime_overlay/app.py`, and possibly `M teddy_patch_extraction_pause.py` to recognize verified *already-applied* app pause markers while still applying the entrypoint half. Exact patch-method, impact on imports/other smoke and total changed paths are **CHECK_REQUIRED**; do not implement or assume a valid three-file candidate until bounded feasibility and preservation tests. Dockerfile, hash manifest, existing services, NAS/DB and Stage9/11/12 are out of scope.
- **Build sequencing decision:** Teddy prefers one shared Docker image build **after approved deduplication candidates are finished**, with bounded offline checks per candidate. Do not repeatedly build per file; only perform a fresh DLSS-001 resource/concurrent-download preflight immediately before any later separately approved build. `P04_SECOND_CANDIDATE=PROPOSED_NOT_APPROVED`; `PRODUCT_SOURCE_CHANGED=NO` **for this checkpoint**; `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.

## DLDWS-001 P04 STORAGE SINGLE-SOURCE — CANONICAL SOURCE PROMOTED (2026-11-11 09:21:38 KST)

- **GitHub post-push verification (2026-11-11 09:24:07 KST):** Product-source commit `eea42f508ea9c7b8aa349f0725eb9ff04ea40d92` fast-forwarded the selected branch. Independent remote tree/file readback: `HEAD_MATCH=PASS`, `teddy_storage.py` Git blob exactly equals old effective Overlay blob `6634614ed02f3ec58981d3a57ae44d86c2271cb2`, duplicate Overlay storage absent, Dockerfile and final storage hash manifest unchanged, five canonical documents present. GitHub Actions `Project Governance` run `42930979769` **SUCCESS**. **Product source promoted, not built or deployed**; `PRODUCTION_CHANGED=NO`, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`.

- **Teddy's new explicit approval:** "응 승인해" in response to the separate request to promote the **exact reviewed two-file patch** to GitHub `ssikgun/missav-dlp-web:teddy-subtitle-stage11`. This supersedes the earlier isolated-candidate-only prohibition for **this GitHub source promotion only**; it does **not** approve Docker build, image cutover, production deployment, NAS/DB/Jellyfin writes, functional redesign, or other files. Both workstreams retain `DLDWS-001 / IN_PROGRESS`.
- **Exact product diff:** `M teddy_storage.py` (new root file is byte-identical to the **previous effective** `downloader_runtime_overlay/teddy_storage.py`), `D downloader_runtime_overlay/teddy_storage.py` (repository duplicate only; no live data deletion). Prior effective/final and promoted root SHA-256: `d678abce28a0545d7e9d47633f79cff729c18d7e9436b82c2c31c2921fe914f9`. Independently checked reviewed patch SHA-256: `c27500b02459612036c90df66fdf219f76102ff90baae9c28a24eb5c241fdae1`. Base HEAD before this promotion: `bd06e574c5c1919710511fd9c5a8950265f1f7f3`.
- **Unchanged:** Dockerfile, `downloader_runtime_overlay/dldws001-source-sha256.txt`, tests, all other product files, both approved contracts and routing, Stage9/11/12, Writer socket and DLSS-001, deployed containers/services, live user files.
- **Evidence boundary:** Earlier reported bounded offline syntax/import, site routing, `TEDDY_FINAL_DIR`, one synthetic same-filesystem collision-preservation and normal publication case: PASS. Source bytes are identical to prior effective storage source. **Docker image build, recovery after restart, SSH/NAS, cross-filesystem publish, runtime/prod equivalence: UNKNOWN/NOT_RUN.** Existing local recovery-path hash question remains CHECK_REQUIRED (not confirmed defect, no behavior change).
- **Next decision:** Separate Teddy authorization for bounded Docker build only, subject to DLSS-001 build/download resource-safety preflight; guarded production rollout needs another separate approval. `P04_SOURCE_PROMOTION=COMPLETE`; `P04_BUILD=NOT_RUN`; `PRODUCTION_CHANGED=NO`; `DEPLOY=NOT_RUN`. Technical source promotion is **not** product/runtime PASS.

## DLDWS-001 P04 STORAGE ISOLATED TWO-PATH CANDIDATE — OFFLINE PASS WITH UNKNOWN (2026-11-11 09:12:05 KST)

- **Source/evidence:** Teddy shared Codex's bounded offline report for canonical source `b53bb3d41dea156fb05baf25e38151c5ef65756f`; candidate directory `/tmp/dldws-p04-b53-candidate`, patch `/tmp/dldws-p04-b53-storage.patch` and hashes `/tmp/dldws-p04-b53-hashes.txt` (also attached to ChatGPT). `DLDWS-001` matched both Downloader and Writer authorization; original protected and canonical worktrees and production remained unchanged per report.
- **Exact two-path candidate:** `M teddy_storage.py`, `D downloader_runtime_overlay/teddy_storage.py`; old root SHA-256 `b45521a8fa8c325787f116be6b4b88cdbc6f708e47d30c35576600382972f74d`, old effective Overlay and new candidate root SHA-256 `d678abce28a0545d7e9d47633f79cff729c18d7e9436b82c2c31c2921fe914f9`. Patch SHA-256 `c27500b02459612036c90df66fdf219f76102ff90baae9c28a24eb5c241fdae1` was **independently confirmed from uploaded bytes**. Independent in-memory unified-diff replay against canonical GitHub root+Overlay source verified exactly two paths, deletion of the 1,863-line duplicate, and resulting root **byte-identical to prior effective Overlay**; no application of this candidate to canonical/production. Existing Dockerfile's final-overlay file resolution and `dldws001-source-sha256.txt` storage entry match the proposed bytes (static source only).
- **Bounded offline tests (Codex report):** Python syntax/import, four site classifications, `TEDDY_FINAL_DIR`, synthetic same-filesystem existing-file collision preservation and normal publish, `git diff --check` and reverse-patch check passed. No new test source/Dockerfile/manifest edits. `FINAL_RUNTIME_BYTES=SOURCE_STATIC_PASS` (built image not checked); `EARLY_BUILD_COMPATIBILITY=BOUNDED_OFFLINE_PASS`; `STORAGE_COLLISION_SAFETY=ONE_SYNTHETIC_CASE_PASS`.
- **Not verified:** Restart recovery, SSH/NAS transfer, cross-filesystem final publish, actual Docker build/image file identity and operating service behavior are `UNKNOWN/NOT_RUN`. The existing local crash-recovery branch's possible hash-identity gap remains `CHECK_REQUIRED`, **not a diagnosed defect or approved behavior change**. `STORAGE_RECOVERY_SAFETY=UNKNOWN`; `PRODUCT_CANONICAL_CHANGED=NO`; `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.
- **Next user decision:** Whether to separately authorize **canonical product-source promotion** of exactly this reviewed two-path patch (with SHA preflight and readback), without new behavior, Dockerfile/manifest/test modifications, image build or production deployment. Current approval covers only isolated candidate/offline checks. No source promotion is inferred.


## DLDWS-001 P04 STORAGE SINGLE-SOURCE OFFLINE CANDIDATE — TEDDY APPROVED (2026-11-11 KST)

- **Current route (unchanged):** `DLDWS-001 / IN_PROGRESS`; required workstreams `downloader,discovery-writer-safety`.
USER_APPROVAL: Teddy replied "응 승인할께" to the explicit 2026-11-11 proposal for **only** P04's first `teddy_storage.py` single-source isolated candidate and offline representative checks; source promotion, Docker build and operational deployment were explicitly excluded.
SOURCE_BASE_SHA: 858f4473534fa1c4e882df2ab30a340b69af2e66
ALLOWED_PRODUCT_CANDIDATE_PATHS: `teddy_storage.py`; `downloader_runtime_overlay/teddy_storage.py` (duplicate removal only inside isolated candidate).
AUTHORIZED_SCOPE:
- First verify latest `ssikgun/missav-dlp-web:teddy-subtitle-stage11` HEAD, root AGENTS.md/common and both paired DLDWS contracts and task approvals; use a **new clean isolated candidate copy** pinned to the verified source, preserving both the old protected dirty tree and the clean audit checkpoint.
- Read-only inspect two storage sources, final Overlay SHA manifest and Dockerfile early `site_key_for_url`/final-path marker checks; resolve feasibility and source/ownership/protection constraints before editing. Do not assume the root bytes can be replaced safely until these checks are understood.
- If feasible, make the candidate root `teddy_storage.py` **byte-identical** to the presently effective final Overlay file, and remove only the redundant Overlay storage file **inside the isolated candidate**. Preserve the final effective runtime storage bytes, other Overlay files and manifest, and all existing collision, hash, crash-recovery, partial/resume, no-clobber safeguards.
- Use existing bounded **offline synthetic** inspection/tests only, with temporary files and no real NAS, network, jobs, database or service access: verify candidate diff exactly two paths, early-build site classification and `TEDDY_FINAL_DIR` markers, final-source SHA/Overlay resolution, syntax/import assumptions and at most representative collision/preservation/recovery behavior. If existing fixtures are insufficient, report the gap before adding test code.
- Produce a diff/patch, hash manifest and PASS/UNKNOWN/FAIL report for Teddy/ChatGPT review; **do not** fast-forward product source to canonical GitHub.
PROHIBITED_SCOPE:
- No changes to Dockerfile, `dldws001-source-sha256.txt`, tests or any third product path without separate approval. No live NAS/file cleanup, product behavior redesign, local crash-recovery hash policy fix, Stage9/11/12, Writer socket, DLSS-001, download queue/HLS/MP4, systemd, Docker build, production service, external source publication, protected worktree or GitHub product push.
- Do not silently expand a simple deduplication into a general refactor or add test infrastructure disproportionate to this personal-use project (GOV-008).
ACCEPTANCE_CRITERIA:
- Candidate is only an isolated reversible two-path change, root bytes exactly equal prior final Overlay storage; final effective source/content and required checks preserved, any uncertainty reported. Technical offline PASS is **not** image build/production feature PASS. `PRODUCT_CANONICAL_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.
NEXT_DECISION:
- After Codex's evidence, Teddy separately decides whether to promote the exact reviewed candidate to GitHub canonical, and later whether to authorize an isolated build, then a guarded operating deployment. No approval inferred from this record for those stages.


## DLDWS-001 FULL STATIC STRUCTURE AUDIT — P04 STORAGE FIRST CANDIDATE (Codex report 2026-11-11 08:34:56 KST)

- **Final read-only decision support:** Codex's static assessment at `c6842e2e0482dda6d54843b7fce2118b1d20bbac` proposes **`teddy_storage.py` root/Overlay single-source consolidation** as P04's smallest first candidate, **not an approved implementation**. The next choice belongs to Teddy. The conditional second candidate is reusing a minimal post-Overlay storage collision/preservation smoke only if existing checks are inadequate; do not create another test framework. Four other root/Overlay pairs remain high-dependency and are not selected.
- **Independent source cross-check:** GitHub SHA, complete tree `620` tracked files/`424` Python, differing storage root/Overlay blobs, final Dockerfile Overlay COPY and final `teddy_storage.py` manifest hash verified. Dockerfile also performs earlier `site_key_for_url` storage smoke (line 71) and `TEDDY_FINAL_DIR` check (line 159), so proposed root replacement must preserve both intermediate checks **as well as** the final Overlay behavior. Runtime image or production safety was not tested.
- **Data safety uncertainty:** The Overlay local/mounted `_publish_pending_task_unlocked` crash-recovery branch accepts an existing final destination when the source is missing without an obvious in-branch equivalent to SSH hash comparison. Upper-layer identity/ownership preconditions and actual exploitability are **CHECK_REQUIRED**, not a confirmed bug and not an automatic change to the P04 refactor. Preserve existing collision, no-clobber, SSH hash, partial/resume and cleanup gates; do not combine unrelated behavioral fixes with source deduplication.
- **Detailed assessment:** `docs/handoff/missav-dlp-web/DLDWS_STRUCTURE_AUDIT_20261111.md` records first/second candidate paths, risk, required representative verification, future subtitle boundary and UNKNOWNs. Stage9/Stage11/Stage12 internals, DLSS-001 build contention, operations and existing independent active routes remain untouched. `STATIC_AUDIT=COMPLETE_WITH_UNVERIFIED_RUNTIME`; `P04_FIRST_CANDIDATE=PROPOSED_NOT_APPROVED`; `PRODUCT_SOURCE_CHANGED=NO`; `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.
- **Next Teddy decision:** Whether to approve an exact minimal **source-candidate design/validation scope** (root storage becomes byte-identical to currently final Overlay and the duplicate Overlay file is removed, only after early-build contracts are satisfied). Any code/manifest/build/test/production step needs explicit task-scoped approval and evidence; no approval is inferred from this audit.


## DLDWS-001 PATCH AND CROSS-STAGE INTERFACE STATIC CHECKPOINT (2026-11-11 08:05:11 KST)

- **Codex static report from clean isolated source:** at `33d24f6a6fe72c9a47166ab67a18266487a40acf`, confirmed Downloader/Writer `DLDWS-001` scope and untouched production/protected tree. Independent GitHub readback verified **24 tracked root `teddy_patch_*.py` vs 22 direct Dockerfile patch calls**; the two not directly invoked are `teddy_patch_mobile.py` and `teddy_patch_proxy_singleflight.py`. Dockerfile patch target matrix and full interface observations are Codex-reported static evidence, not test or live runtime PASS.
- **Key boundary:** Most patch changes to root app/bootstrap/entrypoint/HTML are overwritten by the final Overlay COPY, but modified `teddy_network.py`, `teddy_proxy_pool.py`, `teddy_generic.py`, `templates/teddy-proxy.js`, downstream patch script and generated PWA icon can survive. Intermediate checks also depend on the patch sequence. No patch/Overlay deletion justified from overwrite alone. Downloader completion and Stage9 media are distinct; Writer socket supports deletion preflight/mark-absent, not generic new holding registration. Stage11 normal queue seeds Stage12; Stage11 controller owns generation results and Stage12 owns state/publication. Exact runtime equivalence/production source remains unverified.
- **Durable detailed evidence:** `docs/handoff/missav-dlp-web/DLDWS_STRUCTURE_AUDIT_20261111.md` contains all 22 static write targets, surviving effects, pre/post-Overlay smoke boundary, completion/Stage9 interface and Stage11/Stage12 state boundary, future subtitle connection points and UNKNOWNs. It is a read-only audit artifact; **Stage9/11/12 internal product implementation or their contracts are unchanged.**
- **Status/next:** `PATCH_STATIC_MAP=REPORTED`, `CROSS_STAGE_INTERFACE=REPORTED`, `RUNTIME_TEST=NOT_RUN`, `P04_CANDIDATES=NOT_SELECTED`. Next, under the existing DLDWS-001 read-only approval, compare structure/duplication and rank 1–3 small P04 options with exact files, risk and bounded acceptance; ask Teddy before implementation or any contract/workstream expansion. `PRODUCT_SOURCE_CHANGED=NO`; `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.


## DLDWS-001 PHASE-1 WHOLE-REPOSITORY STRUCTURE AUDIT PARTIAL (Codex report 2026-11-11 07:58:54 KST)

- **Snapshot and evidence:** Codex reported safe fast-forward of isolated checkout `/tmp/downloader-audit-a2316-1794301122` to `915bc41a650646ecaf17088f67ca29496e140566`, exact HEAD and clean status, protected dirty tree unchanged, `DLDWS-001` jointly authorized (common v1.0.1; Downloader/Writer contracts v1.0.0). Independently checked canonical HEAD, GitHub recursive tree `619` tracked blobs / `424` Python files (not truncated), Dockerfile macro order, final Overlay COPY and `CMD ["python","teddy_bootstrap.py"]`; other detailed runtime and call-path findings remain Codex's reported static observations.
- **Partial static map:** Reported exclusive file-name/path inventory categories sum to 619; 24 `teddy_patch_*` files exist (not all proven build invoked). Dockerfile uses `COPY . .` and earlier safety Overlay copy, source/patch/UI/ownership checks, followed by `COPY downloader_runtime_overlay/ /app/`, final SHA/compile/smokes and bootstrap CMD. The final-source hash manifest covers 10 paths; final Overlay supplies the five differing root-vs-Overlay paths (`app.py`, `teddy_bootstrap.py`, `teddy_entrypoint.py`, `teddy_storage.py`, `templates/index.html`), while prior single-source `teddy_generic.py`, `teddy_routing.py`, `teddy_downloader_admin.py` remain root-owned. Root files have intermediate build/patch roles, not safely removable without proof.
- **Risk boundary observed:** The five Overlay differences contain job persistence/retry/health controls, bootstrap guard ordering/MP4 queue, HLS transport protections, NAS collision/no-overwrite/hash checks, and final UI assets. Codex traced representative UI/API -> queued download -> HLS/generic -> MP4 queue -> verified storage; Discovery/Writer socket, Stage9 media jobs and Stage12 subtitle status APIs are distinct interfaces. These are *partial static mappings*, not a runtime build, production file identity check or cross-stage product PASS.
- **Still missing, not silently promoted to PASS:** An exhaustive patch-by-patch write-target and surviving-effect matrix, per-file runtime-use classification, full Stage9 completion / Stage11 processing/failure / Stage12 publication interface boundaries, actual running-image provenance, and the risk-ranked P04 shortlist. `AUDIT_PHASE1=PARTIAL`; `FILE_INVENTORY=PASS`; `DOCKER_BUILD_ORDER=PARTIAL`; `CROSS_STAGE=INCOMPLETE`; `P04_CANDIDATE=NOT_SELECTED`; `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`, `PRODUCT_SOURCE_CHANGED=NO`, `PRODUCTION_CHANGED=NO`.
- **Next:** Continue the already approved read-only structural audit from this clean isolated checkout, filling the patch-effects matrix and explicit interface/ownership edges. Do not merge/remove duplicates or change any Stage9/Stage11/Stage12 implementation; P04 implementation requires a separate user decision and aligned authorization.


## DLDWS-001 ISOLATED AUDIT CHECKOUT PREFLIGHT PASS (Codex report 2026-11-10 17:59:05 KST)

- **Reported result:** Teddy forwarded Codex's paused preflight report: `REPOSITORY_IDENTITY=PASS` (`ssikgun/missav-dlp-web`, `teddy-subtitle-stage11`); `REMOTE_SHA=PASS` and `LOCAL_HEAD_MATCH=PASS` at `a2316bef857f20bbd8a95804acb00fce92b88bad`; `ISOLATED_CHECKOUT=PASS` at `/tmp/downloader-audit-a2316-1794301122`; `WORKTREE_CLEAN=PASS`. `COMMON_CONTRACT=PASS` v1.0.1; `DLDWS_AUTHORIZATION=PASS` with Downloader and Writer Safety both `DLDWS-001 / IN_PROGRESS`, contracts v1.0.0 and approved read-only structure audit. GitHub branch HEAD `a2316bef857f20bbd8a95804acb00fce92b88bad` was independently read back on 2026-11-11 KST; isolated executor directory and status are Codex-reported, not independently mounted here.
- **Safety and limits:** `AUDIT_PREFLIGHT=PASS`; `PROTECTED_WORKTREE_CHANGED=NO`, `PRODUCT_SOURCE_CHANGED=NO`, `PRODUCTION_CHANGED=NO` (Codex report). The earlier dirty-local-worktree BLOCKED checkpoint remains historical. **No repository-wide inventory, executable/runtime graph, renewed five-pair comparison, cross-stage interface review, risk classification, or P04 target selection has yet been performed in this attempt.**
- **Next permitted action:** Continue the already approved `DLDWS-001` **read-only** whole-repository architecture audit using only the clean isolated checkout, with actual build order/final Overlay, duplication and static call/dependency map, protection of Downloader/Writer ownership and Stage9/11/12 interface boundaries. Report evidence, unknowns and 1–3 small P04 candidates for Teddy's later approval; do not edit product source, contracts or other workstreams or build/deploy/operate media systems. Update canonical milestones as evidence arrives, keeping source changes and design decisions separate.


## DLDWS-001 FULL-REPOSITORY STRUCTURE AUDIT PREFLIGHT BLOCKED (2026-11-10 17:49:38 KST)

- **Evidence basis:** Teddy supplied Codex's 17:49:38 KST read-only report. The Codex executor reported local HEAD `587ed8c9f79bea2584b4b91b52293527ee9d9e38`, with 584 tracked deletions and one modification; the remote `teddy-subtitle-stage11` HEAD `65b2413d980ce8f9b1077481e46e8a83f64ccaf4` was visible but that commit object was not present in its local repository. GitHub HEAD `65b2413d980ce8f9b1077481e46e8a83f64ccaf4` was independently confirmed from the canonical remote. The dirty worktree was not modified.
- **Result:** `WORKSTREAM_PREFLIGHT=BLOCKED`; `FILE_INVENTORY=NOT_RUN`, `RUNTIME_STRUCTURE=NOT_VERIFIED`, `DUPLICATE_AUDIT=NOT_RUN`, `CROSS_STAGE_BOUNDARY=SCOPE_BLOCKED`, `RISK_CLASSIFICATION=DEFERRED`, `P04_FIRST_CANDIDATE=DEFERRED`. The previous P02 static five-pair comparison is historical evidence, not a result of this attempted whole-repository audit. A prior FNS-267 single-item user-observed end-to-end PASS remains historical and does not satisfy this audit.
- **Safe continuation:** Create an isolated, readable, clean checkout at the then-current verified `teddy-subtitle-stage11` remote SHA; do not repair/reset/stash/clean or delete anything in the protected dirty tree. Revalidate root `AGENTS.md`, common contract/router, Downloader and Writer `DLDWS-001` approvals, then resume only the user-approved static architectural audit. If the remote object cannot be obtained, stop again. Stage9/Stage11/Stage12 are interface/ownership-boundary observations only; P04 implementation still needs separate explicit approval.
- **Change boundary:** This checkpoint only records a blocked result. `PRODUCT_SOURCE_CHANGED=NO`, `PRODUCTION_CHANGED=NO`, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`, `MEDIA_WRITES=0`; contracts/router/task IDs unchanged.


## 2026-11-10 — P08LIB-001 FINAL PASS; Teddy-approved closeout and prior routing restored

- **Final live user acceptance:** After the approved CT108 Downloader-only two-file release, Teddy verified PC layout unchanged and mobile library DB cards in a single column. Authenticated browser Console `GET /api/library` returned `HTTP=200`, `TOTAL=275`, five summary cards, three NAS holdings status sections and five separate Stage12 metrics. `NFO_COUNTS={VALID:275,INVALID:0,ABSENT:0,UNKNOWN:0}`; `POSTER_COUNTS={PRESENT:274,ABSENT:1,UNKNOWN:0}`; poster sum equals 275. Final `P08_FINAL_READONLY=PASS`. The one absent NAS-local Primary poster is an honest inventory result, not a P08 UI failure; the optional Stage9 job-state field remains approved `UNKNOWN` because the web container has no Stage9 DB mount.
- **Prior release and protection evidence:** Pinned image `sha256:99e9223b558ac048d650b4613479f4923eb4ec34f3c6489e59a0f5ae9a10f07c` deployed to `missav-dlp-web` only; previous image and rollback manifest `/opt/missav-dlp-web/backups/p08lib001-deploy-svoyarjp/rollback-manifest.json` retained. SpoofDPI process and Stage9 timer normal, companion containers unchanged. No new product/source image build, runtime modification, NAS NFO/poster edit, DB/Jellyfin write, retry or cleanup is performed by this documentation-only closeout.
- **Teddy's explicit closeout approval:** `응승인해` on 2026-11-10 approved P08 official completion, evidence updates, roadmap/handoff synchronization, and restoration of the four temporarily shared routes from pre-P08 commit `c020a8a9bbf9ac05b34975894edb9dd5d630a275`. `P08LIB-001=COMPLETED` (historical task); this workstream's current metadata below is restored to its prior independent task. All other workstreams including DLHLS-001, DLFR-001, DLSS-001, DLSPD-001, and S11-WX011 remain unchanged. P04 implementation is a future separately approved decision.

## 2026-11-10 — P08LIB-001 CT108 two-file build/deploy and live NFO/mobile checks PASS (FOLLOW-UP)

- **Actual CT108 outcome:** One isolated, pinned-source build completed, image p08lib001-nfo-css:7676f9f-238bbe6e (sha256:99e9223b558ac048d650b4613479f4923eb4ec34f3c6489e59a0f5ae9a10f07c); only teddy_library_api.py and templates/teddy-library.css replaced on old base sha256:7f115859edaa5eb9bd657f74c60741db5ac9d66fdb9667982e67bc7a0a95676f. Build-only preserved/restored old container, then fresh gated Docker Compose image-only deployment succeeded, replacing only missav-dlp-web. New running container ID 6fe1841f2b66b43a8016a9483b6e0017d2c23c12c3b48c692937e3eff83e634f; image/hash, mounts/ports, other containers unchanged and Stage9 timer active/waiting PASS; python and SpoofDPI both running.
- **User-observed product PASS:** Authenticated GET /api/library returned HTTP=200, TOTAL=275, NFO VALID=275, INVALID=0, ABSENT=0, UNKNOWN=0; previously 146/129. Teddy visually confirmed mobile cards are one column. No NAS NFO edits, DB or Jellyfin content writes; no download/retry initiated. Current desktop visual check NOT_YET_VERIFIED.
- **Recovery:** Old image preserved; /opt/missav-dlp-web/backups/p08lib001-deploy-svoyarjp/rollback-manifest.json and SHA256 5bf49b3991aa1d4896227485329b304a0e2f8ab18bdaa7c4249d3ea8f7a1b78a image-only override retained. Shared P08LIB-001 remains IN_PROGRESS; this specific release and live product milestone PASS do not authorize further builds/deployments or settle other workstream goals. Earlier blocked/not-run entries are historical checkpoints, not current runtime status.

## 2026-11-10 — P08LIB-001 two-file integration build and conditional deployment approved; preflight blocked

- Teddy explicitly approved one image build based on the current image with only `teddy_library_api.py` NFO identity correction and `templates/teddy-library.css` mobile layout, and one Downloader-only replacement only after all DLSS A-method safety gates pass. No NAS/DB/Jellyfin writes, other service restarts, or data deletion. Actual PC/mobile and authenticated NFO API validation remain post-deployment checks.
- At this checkpoint remote source was `b87fa0745af9cf5fd7c920daccad22b6501bb2d7`; two candidate SHA256 values match `/tmp/p08-nfo-candidate-manifest.txt`, and running image is `sha256:7f115859edaa5eb9bd657f74c60741db5ac9d66fdb9667982e67bc7a0a95676f`. Four-way authorization and structural governance checks PASS. Existing fresh-retry and SpoofDPI runtime file hashes match the previously verified source.
- PREFLIGHT=BLOCKED: this executor cannot connect to the systemd system bus to verify Stage9 timer; worker/queued and delayed retry idleness, competing builds, exact Compose parity and rollback readiness have not been established. Do not infer idleness from process names. STOP/BUILD/DEPLOY/DOWNLOAD=NOT_RUN; BUILD_COUNT=0. Recheck all gates on actual CT108 before taking any operational action. Existing task IDs, protected checkout and production data remain unchanged.


## 2026-11-10 — P08LIB-001 approved read-only Library NFO identity classification correction (SOURCE ONLY; NO DEPLOY)

- **Observed CT108 facts:** 275 NAS JAV owned-title folders, one recognized `DVD-ID.nfo` or `movie.nfo` each; current Library API showed `VALID=146`, `INVALID=129`, `ABSENT=0`, `UNKNOWN=0`. Read-only XML probe identified all 129 as `MISSING_ID`, without parse/root errors, and **all 129** carry a `<uniqueid>` whose text exactly matches the folder DVD-ID (`UNIQUEID_MATCH=129`, `UNIQUEID_OTHER=0`, `UNIQUEID_ABSENT=0`). This is a Library API strict-`<id>` false-positive, not proven NFO corruption. NAS/DB writes zero.
- **Teddy explicitly approved (`응 승인해`) the narrow policy:** Preserve valid exact `<movie><id>DVD-ID</id>`; when `<id>` is absent, accept exact matching `<uniqueid>` identity only when values do not conflict. Reject mismatched/multiple conflicting IDs, unsafe/malformed XML, duplicate recognized NFOs, and unreadable/unknown inventory as before. Scope is the read-only `teddy_library_api.py` classifier and existing focused offline `teddy_library_api_smoke.py` fixtures. **No edits to NAS NFO, Stage9 creation/writer, media, DB, Jellyfin or existing UI template.**
- **P08LIB-001 shared authorization:** governance,downloader,discovery-writer-safety,stage9-media remain task-id-aligned. This is one approved source/test addition alongside, but separate from, the previously held mobile CSS-only build/promotion approval; **no new build, service deployment, runtime replacement or broader UI release is authorized by this NFO decision**. Full existing smoke and eventual in-service visual/API validation remain pending; expected 275/0 display is not a production PASS until actually observed.

## 2026-11-08 — DLHLS-001 independently routed; existing P08LIB-001 unchanged

- The historical DLHLS-001 approved-scope proposal below remains unchanged, but the current route for this exact three-job HLS recovery is now `downloader-hls-recovery / DLHLS-001`, not the shared UI `P08LIB-001`.
- This Downloader ACTIVE_WORK keeps `P08LIB-001 / IN_PROGRESS` and the existing `REQUIRES_WORKSTREAMS: governance,downloader,discovery-writer-safety,stage9-media`; generic code/queue work still requires separate aligned authorization. UI deployment remains HOLD. No download/retry, product edit, Docker promotion, cleanup, NAS/Jellyfin or TS deletion authorized by this routing record.

## 2026-11-08 — DLHLS-001 proposed scope (user approved; not current routed task)

PROPOSAL_ID: DLHLS-001
PROPOSAL_STATE: USER_APPROVED_SCOPE__ROUTING_PENDING
PROPOSAL_AREA: downloader
RELATED_EXISTING_TASK: P08LIB-001 (UI-only, unchanged and on operational hold)
USER_APPROVAL: Teddy replied “응 승인해” on 2026-11-08 to the separate Downloader HLS recovery work registration and guarded one-item trial plan.

### OBJECTIVE
Recover the three real failed HLS downloads without sacrificing 1,395 preserved .ts fragments or original job records, and prevent recurrence from overlapping Docker image builds/download storage demands. The UI deployment stays deferred until these three errors are resolved.

### APPROVED INTENT AND BOUNDED PLAN
- Preserve original failed task IDs, URLs and status records, .parts folders, resume-plan.json manifests, and 1,395 named TS fragments. Do not weaken HLS plan SHA identity guard. No cleanup or overwrite.
- Run a **read-only** CT108 preflight: current downloader image and process health; actual ongoing download/remux tasks; current free disk plus reserve; three error-state identities/parts/manifests and protected existing output paths; one isolated new-job destination/no collision. No app import, HTTP POST or source fetch in preflight.
- If router/authorization becomes consistent and preflight passes, try **one** isolated, individually bounded HLS recovery job with new identity, preserving original job and all old parts untouched when plans differ. Prefer assessing the zero-fragment task for the representative trial; ensure no other downloads/remux compete and verify destination collision/no-overwrite protection. An existing task's retry button is **not** a safe substitute; it reuses the mismatched resume plan.
- Before any network/start or output writes, prepare concrete execution/rollback and record **operator go/no-go** on current capacity, source viability and output identity. Subsequent two jobs, any NAS final publish, or restoration of UI deployment require new gated evidence and their approved appropriate scope; do not assume one successful job clears all production checks.
- Discuss minimal, generic prevention (block builds while large downloads are active and check required+reserve+build headroom) while preserving download concurrency, globally single MP4 remux, and existing storage guards. Any product code change or Docker rebuild/promotion is a **separate explicit authorization**, not covered by this planning approval.

### PROHIBITED
- Reusing TS under a changed HLS plan without proof; manually editing manifest hash or task ID; lowering free-space reserve; deleting .parts/TS/task state or Docker caches/images; making simultaneous three-job retries; touching NAS/Jellyfin/Stage9 Writer/Stage11 or the protected checkout; touching UI candidate deployment; generic source changes without separate authorization.

### EVIDENCE / ROOT CAUSE STATUS
- 2026-11-07 three storage guard stops at 21:10:45/46 and 21:11:25 occurred when `free < required + reserve`, not physical zero free. Build created image at 21:09:30, log mtime 21:09:32 and Docker/download share filesystem; build causal capacity contribution is plausible, **not proven**.
- Teddy confirmed 21:51–21:52 retries were initiated in web UI; three retry variant URI identities exactly matched original occurrences. Playlist plan semantic SHA mismatches still block recovery; exact differing field/segment is not confirmed. Three old manifests record 1,323/2,061 + 72/2,088 + 0/2,118 TS segments respectively (1,395 total).
- Last observed free space 36.61 GiB is time-specific; cannot assume capacity at recovery.

### ROUTING / START GATE
**DO NOT START PRODUCT/OPERATIONAL WORK YET.** Current `docs/governance/ACTIVE_WORK.md` version 1.0.0 routes `downloader` to a single `TASK_ID: P08LIB-001`, which is a cross-workstream UI-only approval. This new user-approved scope is recorded here without removing or silently substituting `P08LIB-001`; but **DLHLS-001 is not yet an active routable task**, pending a consistent, validator-compatible registration mechanism. Any product edits or live requeue/download are BLOCKED until the corresponding router entry is officially registered and confirmed. Read-only investigation and handoff documentation can continue.

### NEXT DECISION
Determine and record a conflict-free approved downloader task registration that preserves the shared UI task exactly; validate router/ACTIVE_WORK parity; then conduct only the read-only CT108 preflight and report before any one-job network/mutation.

## 2026-11-07 — P08LIB-001 mobile DB dashboard CSS one-build + conditional Downloader-only deploy approved (CURRENT)

- **Teddy explicit approval:** After the 20:36 KST CT108 read-only `BUILD_PREFLIGHT=PASS` (`LIVE_DOWNLOADER`, prior image, rollback directory, Writer group, active Stage9 timer, canonical repo identity, 39.3 GiB free), Teddy replied `승인` to **exactly one new Docker image build** from `teddy-subtitle-stage11` canonical commit `891b736119830e4e32e603016ba01b3439abbe83` (CSS change `a774175cc80a122f3c388bb5f034502c00feaff1`) and, only after image/source/runtime preflight PASS, **one `missav-dlp-web`-only Compose promotion** preserving all existing options and rollback data.
- **Allowed product delta:** `templates/teddy-library.css` only. At `max-width: 720px`, the **Library DB status NAS holdings cards** become a single column; desktop, five-card holdings grid, Stage12 metrics, APIs/logic and data unchanged. CSS source GitHub readback PASS, **new image build and production cutover NOT_RUN at approval registration**.
- **Required gates:** Verify latest origin/ref/contract/workstream identities; the CT108 current container image ID `sha256:ebd164d631450660b79ca29141a3b8c317f71df443b2d209feec51a8a35c000a`, previous retained image `sha256:e2b5918e582397bf9a146319626d069437f89559933a261bb223849bfcf732e0`, backup `/opt/missav-dlp-web/backups/p08lib-db-ui-deploy-20261107-xtxqy4pv`, Stage9, Writer/socket, dependencies, mounts, volumes, ports, user/group, networks, job safety and storage space. Source extraction/build must be isolated from protected dirty worktree and pinned to the exact commit. Build only once, no rebuild/retry if failed. Check new CSS included and all prior overlay SHA/source constraints before deployment. Before any Compose replacement, preserve a **new distinct** rollback point, verify effective Compose image-only delta, and abort on inconsistent or running jobs. Promote only target service with no dependency recreation or pull.
- **Never touch:** general download jobs/results/retries, NFO/posters/subtitles, Stage9 runner/timers, Writer socket lifecycle, Gluetun, Selkies, Stage11, NAS, DB, Jellyfin, existing backup/rollback/images, protected checkout; no auto-rollback or cleanup. Post-deploy check state/config/env parity **as unordered key-value pairs**, HTTP auth/API, actual desktop and iPhone card display. Technical build PASS is not product visual PASS. If any gate fails, stop and report actual live state; do not blindly redeploy or rollback.
- **Shared workstream:** `P08LIB-001 / IN_PROGRESS`, `REQUIRES_WORKSTREAMS: governance,downloader,discovery-writer-safety,stage9-media`. Independent Stage11 stays unchanged. This approval is for the exact mobile CSS-only delta, not broader feature work or future build/deploy.

## 2026-11-07 — P08LIB-001 approved manifest repair after failed dashboard build

- Teddy explicitly approved (`응 승인해`) correction of one stale `templates/index.html` checksum entry and **one** new Docker build attempt, following the real CT108 step 76/80 checksum mismatch. The previous conditional Downloader-only image promotion authorization remains in effect only after all build and live safety gates.
- GitHub source commit `7154446cd026b1a364002c4f47b9bf17a3d2e2c7` changed exactly `downloader_runtime_overlay/dldws001-source-sha256.txt`: old `63fb1807...14733` -> verified HTML SHA256 `84609dc23a2c3583bd099a6a2f0ed7e2301bb7645321e087b73595cb88326563`. Other 9 entries unchanged. Canonical handoff updated with root cause and next gate.
- Status: source patch/readback PASS; `NEW_IMAGE_BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`, product UI/API acceptance INCOMPLETE. Shared `P08LIB-001 / IN_PROGRESS` remains limited to governance, downloader, discovery-writer-safety and stage9-media; independent Stage11 untouched. Preserve existing images/backups/dirty checkout/Stage9/Writer/NAS/Jellyfin, no auto-retry or extra feature/source edits.
- NEXT: one isolated SHA-pinned no-pull CT108 Docker build after fresh read-only safety preflight, then report log and record another handoff checkpoint before gated deployment.

## 2026-11-07 — P08LIB-001 unified DB dashboard visual check + one build/Downloader-only deploy approved

- **New explicit Teddy authorization:** `응 디자인 빌드 운영 배포까지 승인해` immediately after canonical source update `dab56af06451c3f1ba0ad500a70a3e627e530ae2` and documentation checkpoint `b53a498e76f0f4ab46214264fcee116a2839d5f6`. Authorizes verification, one exact-source new Docker image build and, only after safety gates, `missav-dlp-web`-only Docker Compose image promotion, rollback preservation, and post-deployment desktop/mobile and read-only API checks. This replaces the prior new-build/deploy `NOT_AUTHORIZED` for this **exact UI-only** delta; unrelated production writes remain forbidden.
- **Approved design:** `보유 작품 상태` still summarizes NAS holdings subtitle/NFO/poster status from `/api/library`; `Stage12 자막 생성 작업` still shows separate status (complete/pending/retryable/terminal/unresolved) from `/api/subtitles/status` with existing 10-second refresh. The matching full-width responsive cards and headings are presentation changes only; no data merge or business logic changes. Product commit `dab56af06451c3f1ba0ad500a70a3e627e530ae2` changed only `downloader_runtime_overlay/templates/index.html`, `templates/teddy-subtitle-status.css`, and `teddy_library_ui_smoke.py`.
- **Task identity/scope:** Shared `P08LIB-001 / IN_PROGRESS` in `governance,downloader,discovery-writer-safety,stage9-media`; common contract v1.0.1/router v1.0.0, Stage11 S11-WX011 independent. Preserve pre-existing dirty `/opt/missav-pwa-subtitle-stage11` checkout; exact SHA pinned isolated git-archive instead of touching it. No contracts or router modifications.
- **Live baseline last provided by Teddy:** current `missav-dlp-web` image sha256:e2b5918e582397bf9a146319626d069437f89559933a261bb223849bfcf732e0, container 75acda1823ed5085a7e819c16dc3a2309150d6e30dc65516684f59ec9a3d1b91. Existing rollback `/opt/missav-dlp-web/backups/p08lib-css-deploy-20261107-3sgbmcns`, prior images and backups preserved. Fresh read-only preflight required because time/runtime may have changed.
- **Gated sequence:** (1) CT108 origin/branch/remote HEAD, image/container/timer/Writer socket, queue/MP4 active jobs, capacity and preserved rollback recheck. (2) Clean isolated exact SHA archive; run new UI smoke and one no-pull Docker image build with unique tag and SHA label; verify final image embeds precise changed HTML/CSS and previous image/other services untouched. (3) Review static/build evidence and any available representative PC/mobile visual checks; abort on errors. (4) Only if safe and authorized, create distinct rollback metadata+overrides, compare effective Compose with image-only difference, and apply `up --no-deps --no-build --pull never --force-recreate` only to `missav-dlp-web`; verify mounts/env/networks/ports/groups/other containers/Writer socket/Stage9 timer. (5) User-side PC/mobile screenshots and authenticated read-only Library API + Stage12 status checks. No product PASS until actual rendering and APIs observed.
- **Failsafe:** No automatic retries, rollback without verified identity or premature cleanup. No NAS, DB, Jellyfin, Stage9, Writer, Stage11, media job, deletion, broad Compose restart, dependency recreate, image prune or secret disclosure. Current state is APPROVAL_RECORDED; NEW BUILD/DEPLOY NOT_RUN at time of this record.

## 2026-11-07 — P08LIB-001 DB dashboard UI source consolidation (Teddy-approved; not deployed)

- **User approval/current visual finding:** Teddy supplied live desktop screenshots following CSS deployment: holdings cards now span full width with readable dark tabs; the `라이브러리 DB 현황` still shows three full-width holdings summary cards and a separate small left-aligned `자막 처리 현황` block, leading to confusion about similarly named subtitle counts. Teddy requested the proposed unified design (`네 제안대로 수정 해줘`). This is new approval for UI source modification, not a new Docker production deploy approval.
- **Product semantics preserved:** NAS holdings (subtitle/NFO/poster inventory from existing `/api/library`) and Stage12 pipeline progress (completed/pending/retryable/terminal/unresolved, existing `/api/subtitles/status`, 10-second refresh) are separate datasets and remain separate. No API, job/status calculation, Stage12 runner, or automatic refresh behavior changed. They are now visually grouped in one consistent File Management dashboard.
- **Exact source commit:** `dab56af06451c3f1ba0ad500a70a3e627e530ae2` (`fix(P08LIB-001): unify NAS holdings and Stage12 dashboard styling`). Changed only `downloader_runtime_overlay/templates/index.html` (headings `보유 작품 상태` and `Stage12 자막 생성 작업`, clearer data distinction), `templates/teddy-subtitle-status.css` (File Management-scoped full-width grid and matching metric card border/type and mobile auto-wrap), and `teddy_library_ui_smoke.py` (static layout/semantic guard assertions). Existing baseline CSS and API/JS unchanged.
- **Checks:** GitHub canonical branch readback and exact three-file diff PASS; source structure/identity assertions PASS. New Python smoke file contains new checks, but runtime Python smoke execution and real browser rendering of this new source are **NOT_RUN**. Previous screenshot is evidence for the prior deployed CSS layout, NOT this new design. Mark final UI product acceptance as `INCOMPLETE` pending actual desktop/mobile rendering.
- **Production unchanged:** last verified live CT108 Downloader image remains `sha256:e2b5918e582397bf9a146319626d069437f89559933a261bb223849bfcf732e0` and container `75acda1823ed5085a7e819c16dc3a2309150d6e30dc65516684f59ec9a3d1b91`, deployed before this latest source-only change. Existing rollback `/opt/missav-dlp-web/backups/p08lib-css-deploy-20261107-3sgbmcns` is retained. No Docker build/promotion, NAS, DB, Jellyfin, Writer socket, Stage9 timer, Stage11 or user data writes in this step. Preserve isolated dirty local checkout.
- **Next checkpoint:** isolated compile/source smoke and representative desktop/mobile rendering of updated dashboard. A further image build and exact-image production promotion require separate explicit approval and renewed CT108 read-only safety preflight. Shared task `P08LIB-001 / IN_PROGRESS` with governance/downloader/discovery-writer-safety/stage9-media unchanged.

## 2026-11-07 — P08LIB-001 CSS-only production promotion PASS; real visual/API acceptance still pending

- **Real Teddy CT108 deploy output:** `LIVE_PREFLIGHT=PASS`, `ROLLBACK_PREPARED=PASS`, `ONLY_IMAGE_CHANGED=PASS`, `FINAL_GATE=PASS`, `COMPOSE_UP=PASS`, `POSTDEPLOY_RUNTIME=PASS`, `OTHER_SERVICES_UNCHANGED=PASS`, `ROLLBACK_READY=PASS`, `DEPLOYMENT=PASS`, `PRESERVE_ALL_BACKUPS_AND_IMAGES=YES`. This is user-supplied execution evidence, not ChatGPT/Codex operating the host. No automatic retries or rollback were performed.
- **Exact new live Downloader image:** `sha256:e2b5918e582397bf9a146319626d069437f89559933a261bb223849bfcf732e0`, tagged `missav-dlp-web:p08lib-css-1c1c062e-20261107-buildonly`, based on source commit `1c1c062e58f54519caad52d46303c11c6f6e424b`. New container ID `75acda1823ed5085a7e819c16dc3a2309150d6e30dc65516684f59ec9a3d1b91`. Original runtime image `sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31` retained with tag `missav-dlp-web:p08lib-buildonly-3a249f4917d1-r2-20261107`, and earlier image `sha256:ba31ba9cfcc481dc1f658312a3155a3496856008ff4d52f5a652de0766fd0dbe` retained.
- **Distinct fresh rollback:** `/opt/missav-dlp-web/backups/p08lib-css-deploy-20261107-3sgbmcns`, contains rollback metadata and candidate/rollback overrides. Do not delete or prune existing images/backups. Original rollback directory `/opt/missav-dlp-web/backups/p08lib-deploy-20261107-b92t5ncp` must remain intact.
- **Scope / invariants:** New Compose effective settings changed only the allowed image value; bind mounts, environment map, ports, network attachments, Writer group/socket, restart policy, Stage9 timer and Gluetun + both Selkies container identities stayed as before. The single-service `missav-dlp-web` container was recreated once; prior unrelated containers/DB/NAS/Jellyfin/Stage11 untouched.
- **Pending (DO NOT MARK COMPLETE):** `LIVE_PC_MOBILE_UI=NOT_RUN` and `AUTHENTICATED_API=NOT_RUN`. Product/UI visual acceptance still `INCOMPLETE`. Next: representative desktop/mobile live holdings summary 5 cards wrapping naturally (no narrow stacked column or huge blank gap), dark tab contrast, lists/search visible, Library DB tab; then read-only authenticated Library API checks. No further build, Compose mutation, media/DB writes or deletion until separate diagnosis if checks fail. Shared task `P08LIB-001 / IN_PROGRESS` unchanged.

## 2026-11-07 — P08LIB-001 exact-image CSS build PASS, no new deployment (Teddy CT108 log)

- **Teddy's actual CT108 command/log:** `BUILD_PREFLIGHT=PASS`, `SOURCE_IDENTITY=PASS`, `PROTECTED_LOCAL_WORKTREE=UNTOUCHED`, `DOCKER_BUILD=PASS`, `CSS_IMAGE_IDENTITY=PASS`, `PRODUCTION_UNCHANGED=PASS`, `BUILD_CHECKPOINT=PASS`, `DEPLOY=NOT_RUN`. Dockerfile finished step `[stage-0 80/80]`; test admin synthetic `8 PASS / 0 FAIL`; image exported and unpacked successfully. This is real user-provided output, not ChatGPT/Codex running Docker.
- **Pinned source:** exact canonical commit `1c1c062e58f54519caad52d46303c11c6f6e424b` from isolated archive `/tmp/p08lib-css-build-20261107-D5ED1k6m/source`. Build log `/tmp/p08lib-css-build-20261107-D5ED1k6m/build.log`. Dockerfile Git blob `52621b2cc7d6312038e3532ac30104737c7497ae`; CSS blob `b0c199bddfcf09a555b74a5e0e3585d0dc868d5e`.
- **New image:** local tag `missav-dlp-web:p08lib-css-1c1c062e-20261107-buildonly`; exact Docker image ID `sha256:e2b5918e582397bf9a146319626d069437f89559933a261bb223849bfcf732e0`. Embedded CSS SHA256 equals source CSS SHA256. Existing production image remains `sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31`; Gluetun and both Selkies unchanged at build checkpoint. Older rollback image `sha256:ba31ba9cfcc481dc1f658312a3155a3496856008ff4d52f5a652de0766fd0dbe` remains protected.
- **Authorization unchanged:** Teddy has expressly approved visual verification and a new exact-source image build plus Downloader-only production promotion under shared `P08LIB-001` (governance/downloader/discovery-writer-safety/stage9-media). Approval does not cover other containers/Writer/Stage9 timer/Stage11/NAS/DB/Jellyfin, media jobs, deletion, broad rollback, source modification or second build. No new deployment was carried out by this record.
- **Remaining checks:** newly built image is correct as a built artifact, but representative PC/mobile visual rendering and post-deployment authenticated Library API are not verified. Actual new-image deployment and production UI acceptance are both `NOT_RUN`. Do not report production PASS.
- **NEXT one checkpoint:** preserve existing rollback directory and make a fresh distinct backup of exact active Compose+current image; verify active jobs idle; compare effective Compose/ports/mounts/env/network+other-container IDs with image-only override before changing anything. If safe, perform `missav-dlp-web` single-service exact new-image promotion and immediately read-only postcheck. If postcheck differs, stop and inspect; no blind rerun or destructive cleanup.

## 2026-11-07 — P08LIB-001 CT108 read-only prebuild preflight PASS (Teddy's real terminal)

- **Exact source approval checkpoint:** GitHub canonical `teddy-subtitle-stage11` was `bfc59896fd2053f7a5e6cc8753516d69d9a5c10b`, existing approved CSS correction `27de4f0c44f0ef2cd10fdee97501b6cb377577a9`. Teddy's `root@downloader` provided `REPOSITORY=PASS`, `REMOTE_SHA=PASS`; local branch `teddy-subtitle-stage11`, local HEAD `b1bc851f` and `LOCAL_WORKTREE=DIRTY_PROTECTED`. Do not checkout/reset/pull/clean local protected dirty worktree; use a separate SHA-pinned `git archive` after a safe fetch, if needed.
- **Actual production state at read-only checkpoint:** `CURRENT_IMAGE=PASS` (sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31), `RUNNING=PASS`, `NO_RESTART_LOOP=PASS`, `WRITER_GROUP=PASS`, `MOUNTS_14=PASS`, `COMPOSE_FILES_12=PASS`. Gluetun, desktop Selkies, mobile Selkies IDs/status `PASS`; backup directory+three metadata/overrides `PASS`; prior image sha256:ba31ba9cfcc481dc1f658312a3155a3496856008ff4d52f5a652de0766fd0dbe preserved.
- **Worker and resource evidence:** `WRITER_SOCKET=PASS`, `STAGE9_TIMER=PASS`, Stage9 service `inactive` (normal timer-idle state); reported task counts `{'완료': 1}` and MP4 queue counts `{}`; Docker free space `39.48 GB`, available RAM `4.81 GB`. `PREFLIGHT=PASS`, `NO_CHANGES_MADE=READ_ONLY`. No user data/content mutations.
- **Scope:** Existing four-workstream shared `P08LIB-001 / IN_PROGRESS` exact CSS-source image build + single-Downloader promotion approval remains in force; Stage11 is independent. This preflight is **not** the image build/deployment/visual UI acceptance. Do not silently replace the historical postcheck assertion failure; keep it recorded as unresolved origin while present runtime parity has separately passed.
- **Next one checkpoint:** one isolated Docker image build from fresh exact canonical SHA (documentation-only commit follows this note) via an archive, preserving dirty source/operating containers. Build Dockerfile unchanged, emit distinct tag, inspect output and running-service invariants. No deployment until that result is evaluated.

## 2026-11-07 — P08LIB-001 visual validation + one exact-source image build/Downloader-only promotion expressly approved

- **User authorization (current):** After reviewing the GitHub CSS source correction and doc checkpoint, Teddy explicitly stated: `화면 검증과 새 이미지 빌드 배포 모두 승인해`. This supersedes ONLY the previous `no new build/redeploy` restriction for the exact P08LIB holdings-UI CSS correction, within the same registered shared task `P08LIB-001 / IN_PROGRESS` across governance, downloader, discovery-writer-safety and stage9-media. Does not authorize unrelated source/contracts/router changes, data mutations, or subtitle work.
- **Approved source:** canonical branch `teddy-subtitle-stage11`, last product CSS commit `27de4f0c44f0ef2cd10fdee97501b6cb377577a9`, followed by documentation checkpoint `8c124e43097f646b02d63d7b81b93d779c280e31`. Only product delta since the previously deployed source is `templates/teddy-library.css` full-width summary + dark-mode file-management tab contrast. Use clean git-archive exact canonical SHA after this approval record, preserving frozen previous images; avoid dirty checkout and unapproved product edits.
- **Authorized sequence and safeguards:** (1) Real CT108 read-only exact origin/SHA, approved shared task contracts, runtime image/container+other-service IDs, composed settings, attached files/DB/NAS, existing Writer socket/Stage9 timer, current download/remux/queue safety, backup and capacity preflight. (2) One clean, newly tagged isolated Docker image build using the existing unchanged Dockerfile and build-time smoke gates, verifying content and identity. (3) A bounded representative PC/mobile UI layout/contrast check on the candidate where technically feasible, without destructive actions. (4) Provided gates pass and live service idle/safe, exact-image single-service `missav-dlp-web` promotion with image-only override preserving the 11 previous Compose files/mounts/settings, no dependencies recreated. (5) Read-only live authenticated Library API and real PC/mobile visual check; compare current image and other-service identity, record result and preserve rollback.
- **Allowed on safety failure:** STOP, report exact reason; leave running image untouched. If promotion already happened and postchecks fail, do not blindly rerun or roll back; verify live state and only execute exact safe rollback when proven possible. No service-wide Compose down, image prune/pull, queue/retry/resume, media/NAS/Jellyfin/DB edits, Stage9 timer/Writer socket mutation, Stage11 work, or actual UI permanent delete.
- **Acceptance:** All checked image/build/source and single-service/other-service/runtime invariants PASS; representative PC and mobile holdings display the five summary cards across available width or responsively wrapped, content directly below, dark-mode tabs readable; read-only Library API matches existing holdings. Distinguish visual evidence from static smoke, and technical build/deploy PASS from full product PASS. Record checks on exact image, not just source.
- **Status:** APPROVAL_RECORDED; NO NEW BUILD/DEPLOY HAS BEEN RUN by this record. Existing running image remains `sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31` as last verified by Teddy. Existing rollback `/opt/missav-dlp-web/backups/p08lib-deploy-20261107-b92t5ncp` must be retained; before any new deployment create a distinct preserved rollback record. Current next checkpoint is read-only CT108 preflight, not a mutating command.

## 2026-11-07 — P08LIB-001 approved CSS source-only correction, visual check pending

- Teddy's real CT108 read-only post-deploy verification: RUNTIME_CHECKS=PASS, image sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31 active, settings/mounts/other containers/Writer socket/Stage9 timer PASS; LIVE_UI_API=NOT_RUN.
- User screenshots: holdings summary cards collapsed into narrow right column with large blank area; dark-mode file-management tabs too faint. Runtime markup/CSS read-only markers LAYOUT_MARKUP, FLEX_LAYOUT, SUMMARY_SHRINK_BLOCK and CARD_GRID PASS; DARK_TAB_OVERRIDE=NOT_FOUND.
- Teddy explicitly approved source-only CSS fix, PC/mobile validation and GitHub promotion; NOT a Docker build or redeploy.
- Exact product commit: 27de4f0c44f0ef2cd10fdee97501b6cb377577a9. Only templates/teddy-library.css changed: full-width holdings summary, dark file-management tab contrast. Existing auto-fit 170px metric grid and responsive breakpoints untouched.
- Source structural assertions 8/8 PASS, GitHub changed-file readback PASS, mobile stylesheet has no conflicting selectors. Actual PC/mobile rendered visual tests and live authenticated API NOT_RUN. Source fix is NOT YET in current running Docker image; product/UI acceptance remains INCOMPLETE.
- Protected: no Docker build/rollback/redeploy, NAS/DB/Jellyfin/Writer/Stage9/Stage11 operations, download queue actions or deletion. Preserve rollback at /opt/missav-dlp-web/backups/p08lib-deploy-20261107-b92t5ncp. Shared P08LIB-001 IN_PROGRESS and separate Stage11 S11-WX011 unchanged.
- NEXT: isolated PC/mobile visual check of exact committed source; new Docker build/deployment require separate explicit approval. Previous postcheck AssertionError remains historically unresolved; do not relabel it as diagnosed.

## CURRENT P08LIB-001 CT108 SINGLE-SERVICE DEPLOY ATTEMPT — POSTCHECK ASSERTION FAILURE (2026-11-07 KST)

- **Real CT108 output supplied by Teddy (not a Codex execution):** The previously approved precise P08 Docker service-only promotion script was run at `root@downloader`. It reported `LIVE_PREFLIGHT=PASS`, `DEPLOY_CONFIG_ONLY_IMAGE_CHANGED=PASS`, `ROLLBACK_PREPARED=PASS`, and `COMPOSE_UP=PASS`; then `PHASE=APPLY_ATTEMPTED`, `DEPLOYMENT=CHECK_REQUIRED`, `ERROR_TYPE=AssertionError`, blank `ERROR=`, `NO_AUTOMATIC_ROLLBACK=SAFETY`.
- **Rollback artifacts:** `/opt/missav-dlp-web/backups/p08lib-deploy-20261107-b92t5ncp`. Retain the source image `sha256:ba31ba9cfcc481dc1f658312a3155a3496856008ff4d52f5a652de0766fd0dbe`, candidate `sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31`, 11 original Compose files, candidate and rollback JSON overrides, and metadata; no secret values to be written to canonical docs.
- **Important status distinction:** Docker Compose `up -d --no-deps --no-build --pull never --force-recreate missav-dlp-web` returned success, which indicates the one-service recreation command completed; **the failing assertion is not yet identified**. No evidence yet whether the exact new image is actually running healthy, whether all settings/other service IDs match, or whether read-only UI/API checks pass. **Do not report `DEPLOYMENT=PASS` or `DEPLOYMENT=FAILED` without post-state evidence.** The old container may have been replaced already.
- **Safety:** Explicitly **do not rerun the mutating deploy script**; do not initiate automatic/manual rollback until read-only state is inspected; preserve all files, queue, DB, NAS, credentials, Git worktrees and Stage9/Writer/Stage11. P08 shared approval and contract/version/task state remain unchanged. No additional build/pull/prune.
- **Next single checkpoint:** Read-only inspect the running Downloader ID, `.Image`, status/restart/health, exact old/new image IDs, live image tag, required mount/network/group/ports and environment parity using **maps rather than order-dependent lists**, other three container IDs/start timestamps, Stage9 timer/service, Writer socket, and rollback directory files. Display PASS/CHECK_REQUIRED by category, not secret values. If the root cause is a nonsemantic environment list ordering difference, verify actual key/value equality without printing values. After diagnosis, decide a safe next action; **`LIVE_UI_API=NOT_RUN`**, `DEPLOYMENT=CHECK_REQUIRED`.

## CURRENT P08LIB-001 EXACT-BUILT-IMAGE PRODUCTION PROMOTION — TEDDY APPROVED (2026-11-07 KST)

**Explicit user approval:** After the verified one-time P08 Docker build PASS and GitHub evidence commit `32c029493733f6df356f7e5755d9994730f80ae1`, Teddy answered **"응 승인해"** to the proposed next phase: promote **the already-built exact P08 image** to the running Downloader only, keep existing production image as rollback, and then perform a brief real PC/mobile Library UI and authenticated API check. The shared task stays `P08LIB-001 / IN_PROGRESS`, requiring `governance,downloader,discovery-writer-safety,stage9-media`; independent Stage11 `S11-WX011` and all contracts/router remain unchanged. This is **approval to prepare and execute a carefully gated promotion**, not evidence that any deployment has happened.

### APPROVED_SCOPE — EXACT-IMAGE DEPLOYMENT WITH PRECONDITIONS
- **Release candidate:** locally built CT108 tag `missav-dlp-web:p08lib-buildonly-3a249f4917d1-r2-20261107`, expected exact Docker image/index ID `sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31`, revision label `3a249f4917d122b95b67ae42fb52ce16f9d96a7d`, build log `/tmp/p08lib-build-r2-UaeJAav1/build.log`. Build was already completed; **do not rebuild/pull/retag/prune** it.
- On real CT108 `root@downloader`, first perform **read-only** preflight of the exact local image ID/revision and relevant application files, live Downloader and Gluetun/Selkies identities, current effective Compose file set/overrides/service/config, active download/remux/queue states, persisted work/NAS mounts, Writer connectivity/mount/group, Stage9 timer/service and disk/memory safety. Stop without mutation on identity drift, unsafe active jobs, missing rollback image, incomplete Compose provenance or uncertain backups. Confirm protected running image is still `sha256:ba31ba9cfcc481dc1f658312a3155a3496856008ff4d52f5a652de0766fd0dbe`, unless a later independently verified source-of-truth supersedes this approval.
- Preserve an exact rollback path to the existing image and all original effective Compose configuration, mounts, network, environment/secret references, ports, group permissions, working storage and service dependencies. Any backup created must avoid exposing credentials and must not overwrite pre-existing artifacts. Do not wipe, reset or mutate application queues/jobs.
- Once preflight and rollback checks pass, change/recreate **only Docker service/container `missav-dlp-web`**, using the exact existing Compose configuration plus only a narrowly scoped image selection for the above frozen candidate; allow no dependent service re-create/update. Do not restart or alter `gluetun-missav`, either Selkies container, external Writer, Stage9 timer/service or Stage11.
- Immediately compare image/container identity, required mounts/settings and dependent container before/after snapshots, confirm Downloader running without restart loop, and do minimal authenticated read-only `/api/library` and browser PC/mobile Library UI checks (five present-holdings cards, NFO/poster/subtitle sections, existing file navigation/play/download and permanent-delete protections **without performing a delete**). Report Stage9 status `UNKNOWN` rather than inventing counts if its DB is not mounted. Preserve the historical Stage12 status panel and distinction from current holdings.
- If actual rollout fails and a safe exact rollback can be demonstrated from the preserved Compose/image (no destructive effect on active jobs), restore the original Downloader image only and verify it. If rollback conditions are uncertain, **stop and report** rather than guess or loop.

### PROHIBITED_SCOPE
No Docker build/retry, code or smoke edits, Dockerfile/requirements modification, remote image push/pull, service-wide `compose down/up`, Docker system prune, old image or log cleanup, app queue recovery/resume/retry, downloads, Writer socket lifecycle changes, Stage9 worker/timer actions, NAS/Jellyfin/production DB writes, subtitle model/publication, actual file deletion or destructive UI test. Preserve all existing files and state.

### ACCEPTANCE / EVIDENCE / NEXT
- `DEPLOYMENT_APPROVAL=YES`; `DEPLOYMENT_EXECUTION=NOT_RUN` until CT108 real logs confirm actual image promotion. Prior `BUILD_ONLY=PASS` and `RUNNING_CONTAINERS_UNCHANGED=PASS` remain unchanged historical evidence.
- One checkpoint at a time: **NEXT immediate** = CT108 bounded read-only exact-image, operating Compose/service, queue and rollback preflight; then formulate/run a precise guarded deployment command using observed configuration. Record major execution and real UI/API outcome in these four ACTIVE_WORK files, `CURRENT_HANDOFF.md`, and `WORK_ROADMAP.md`.
- Production PASS requires actual container image identity/readiness, preserved services/data, and representative authenticated real Library UI behavior; not just image build or offline smoke PASS.

## CURRENT P08LIB-001 ONE-TIME ISOLATED DOCKER BUILD RETRY — REAL CT108 RESULT PASS (2026-11-07 KST)

- **Evidence:** Teddy's own CT108 `root@downloader` terminal transcript (not a Codex execution). Fresh origin `teddy-subtitle-stage11` matched exact source commit `3a249f4917d122b95b67ae42fb52ce16f9d96a7d`. Clean isolated `git archive` at `/tmp/p08lib-build-r2-UaeJAav1/source`; Dockerfile Git blob `52621b2cc7d6312038e3532ac30104737c7497ae`, navigation smoke blob `54cfab3332ee2a4975fa7d5e9b5be641675afcdf`, Overlay HTML SHA256 `63fb18077033ddd82e1785f2018622e5aeaf44007a8d8e34b550e50573b14733` all matched. `SOURCE_PREFLIGHT=PASS`.
- **Exactly one user-approved retry consumed:** unchanged Dockerfile and smoke, `docker build --progress=plain --pull=false`, tag `missav-dlp-web:p08lib-buildonly-3a249f4917d1-r2-20261107`. `BUILD_EXIT=0`. Dockerfile `77/80` navigation smoke PASS, `78/80` P08 final Overlay Library UI smoke PASS, `79/80` admin synthetic smoke `8 PASS / 0 FAIL`, `80/80` PASS; image export/unpack complete.
- **Built image identity:** `sha256:146e6bc04ff52e38a14483a4e3bc0eb06df4571bd6e40e4f0a52534d9ecdec31`; Docker-reported `SIZE=346117613` bytes; OCI revision `3a249f4917d122b95b67ae42fb52ce16f9d96a7d`; build log `/tmp/p08lib-build-r2-UaeJAav1/build.log`. Prior failed log `/tmp/p08lib-build-ivpIA4gM/build.log` and earlier images were not cleaned/pruned by the build command.
- **Operational invariance:** `RUNNING_CONTAINERS_UNCHANGED=PASS` (Downloader, Gluetun, desktop/mobile Selkies); `COMPOSE_UNCHANGED=PASS`; Stage9 timer `active/waiting`, service `inactive`, `Result=success`. The build did not deploy/recreate/restart services, modify application/source/tests, or write NAS/DB/Jellyfin/Writer/Stage11.
- **Outcome:** `BUILD_ONLY=PASS`; `APPROVED_RETRY=CONSUMED`; `DEPLOY=NOT_RUN`; `LIVE_P08_BROWSER_UI=NOT_RUN`. Technical build PASS is not product acceptance. Preserve both new and old images; running production image remains `sha256:ba31ba9cfcc481dc1f658312a3155a3496856008ff4d52f5a652de0766fd0dbe`. Keep shared `P08LIB-001 / IN_PROGRESS`, `REQUIRES_WORKSTREAMS: governance,downloader,discovery-writer-safety,stage9-media`, all contracts/router and separate Stage11 untouched.
- **NEXT_DECISION:** Teddy must separately approve any further isolated image-content check and eventual exact-image production deployment with rollback plus limited authenticated UI/API validation. No second build retry, automatic promotion or cleanup is authorized.

## CURRENT P08LIB-001 ONE-TIME ISOLATED DOCKER BUILD RETRY — TEDDY APPROVED 2026-11-07 KST

**Explicit user approval:** Teddy answered "승인해" to a request for exactly **one additional isolated Docker image build attempt** after the previous source-pinned build failed at Dockerfile `77/80` on a stale navigation smoke label. This supersedes only the exhausted *single-build-attempt limit* of the 2026-11-06 P08 build-only phase, not its no-deploy/no-write/source-freeze protections. Shared workstream identity remains `P08LIB-001 / IN_PROGRESS`, requiring `governance,downloader,discovery-writer-safety,stage9-media`. Contracts/router and unrelated workstreams remain unchanged.

### APPROVED_SCOPE — ONE RETRY ONLY
- Prior fix `teddy_file_management_navigation_smoke.py` was promoted at `0549f2e475a85aa46d025f4b1e2a5a24aab9f1f1`; real CT108 SHA-pinned two-phase `BASE_HTML_SMOKE=PASS` and `FINAL_OVERLAY_SMOKE=PASS` were supplied by Teddy; handoff-readback checkpoint was `ea6332d98cfeb28632314502ab9911e6298cd1cf`.
- After confirming newest canonical SHA and exact source identity, real CT108 (`hostname=downloader`, PID1 `systemd`), Docker/Stage9 state, running containers and RAM/disk budget, perform **one** uniquely tagged Docker build from a clean `git archive` of the exact promoted SHA in an isolated temporary directory with the **unchanged** Dockerfile, existing manifest and existing smoke tests. Preserve the former failed build log and all images/source candidates.
- Inspect build exit, smoke logs, final image ID and relevant source files, and compare before/after production container identity/state and Stage9 timer/service. If failure or material safety mismatch: stop; report and record evidence. No automatic second attempt.

### PROHIBITED_SCOPE
No application or test-source changes, skipping/relaxing smoke or manifest, Dockerfile/requirements edits, Docker Compose, live container deployment/recreate/restart, Stage9 timer/service changes, Writer socket actions, Stage11/Stage12 work, NAS/Jellyfin/DB reads beyond approved static boundaries or any writes, downloads, external publication, cleanup or image pruning. Docker build may only perform its existing declared build-time network/dependency operations.

### ACCEPTANCE_CRITERIA
One clean, exact-commit, uniquely tagged isolated Docker build completes all in-Dockerfile checks; generated image content/ID are recorded; Docker/Stage9 operational state remains unchanged. A build-only technical PASS is not a deployment or product/UI acceptance; deployment needs new explicit approval.

### EVIDENCE
Teddy approved the reattempt immediately following a real CT108 two-phase navigation smoke PASS and explicit question whether to retry one isolated Docker build. Previous failed build result and `/tmp/p08lib-build-ivpIA4gM/build.log` remain historical evidence, not deleted or overwritten.

### NEXT_DECISION
Review real CT108 one-build output; if PASS, decide separately whether to approve isolated image-content checks and eventual production deployment; if FAIL, require a fresh diagnosis/approval before another attempt.

## CURRENT P08LIB-001 ISOLATED DOCKER BUILD-ONLY PHASE — TEDDY APPROVED 2026-11-06 KST

Teddy explicitly approved the next **build-and-inspect-only** step after the six-file P08 canonical source promotion `a8e9156bfc0a966ea3af3778aacd11c02ec719fa` and documentation readback `651b90f8de42aa4ff32e7e5a0f28f53c01382811`. This temporarily supersedes the earlier P08 offline-only **Docker image build prohibition only for one bounded isolated build**; all other old protections and task boundaries remain. The four-workstream shared task remains `P08LIB-001 / IN_PROGRESS`; contracts and router are unchanged.

## OBJECTIVE

Build the exact newly promoted P08 Downloader image in a new isolated clean source directory, verify its existing Dockerfile-provided smoke gates and image contents, and prove the running Downloader/Stage9/Writer/other services were not changed.

## APPROVED_SCOPE

- First verify fresh canonical `teddy-subtitle-stage11` HEAD, the six P08 product blob SHAs and matching four-workstream authorization; use a clean SHA-pinned isolated checkout, not the dirty old candidate or live operational source directory. Confirm real CT108 Docker/host available disk, memory, active jobs and safe build budget before starting.
- Use the existing unmodified Dockerfile and requirements, with a **unique non-operational build-only image tag**; do not reuse or replace the current production image/tag. An ordinary Docker build may install its declared dependencies and run its existing in-image tests. No unapproved code fixes after a failure.
- Record build exit, resulting image ID/size and source content/manifest for the final Overlay HTML, API, shared JS/CSS and relevant smoke files. Image-only inspect and, only if needed, a bounded disposable `--network none`, no-operational-mount, read-only-root test container are permitted; never launch the app or attach production sockets, directories, databases, NAS or Jellyfin credentials.
- Compare before/after read-only Docker container IDs/images/status/start times of running Downloader and companion services and Stage9 service/timer state. Preserve the built image and prior images for explicit later deployment/rollback decisions.
- Own exact-source isolated Docker image build and image-only inspection; no running production container change.

## PROHIBITED_SCOPE

- No Docker Compose `up`/recreate/restart/deploy, existing image retag/replacement, production web access tests or login, service/timer start/stop, stage9 DB mount, Dockerfile/requirements/product source/test edits, extra OS/daemon changes, active job cleanup, image/backup prune/delete, real downloads, NAS/DB/Jellyfin write, Stage9 manual runner, Writer socket mutation, Stage11/Stage12 execution, governance contract/router/task changes. No forced retry of a failed build by modifying application code or relaxing tests. Stop on unsafe resources or identity mismatch.

## ACCEPTANCE_CRITERIA

- Exact branch/source/blob and matched P08 authorization preflight PASS; clean isolated checkout with unchanged production runtime.
- One unique build-only image completes with all mandatory existing Dockerfile smoke checks PASS, and image contents match promoted source; full build logs/output preserved without secrets.
- Production containers, their image IDs/start times, compose config and Stage9 timer unchanged. `BUILD_ONLY=PASS` does not assert browser/NAS/Jellyfin product acceptance or operational deploy PASS.

## EVIDENCE

- Teddy directly answered “응 승인해” to the specifically proposed isolated Docker image **build-only** stage on 2026-11-06 KST, after source promotion PASS and explicit warning that production deployment needs a later separate decision.
- Pre-approval canonical product commit `a8e9156bfc0a966ea3af3778aacd11c02ec719fa`; prior documentary HEAD `651b90f8de42aa4ff32e7e5a0f28f53c01382811`. No build has occurred from this authorization record.

## NEXT_DECISION

After bounded CT108 build-only evidence and user review, request a separate explicit approval for production Docker deployment, its rollback/monitoring plan, and live API/browser validation. Do not treat an isolated build PASS as deployment approval.

## CURRENT P08LIB-001 OFFLINE IMPLEMENTATION PHASE — USER APPROVED 2026-11-06 KST

Teddy explicitly approved P08 UI/API source implementation with representative **offline-only** tests after the verified joint registration and CT108 read-only runtime/mount preflights. This scoped implementation authorization supersedes the prior registration-only product-code prohibition **only for the allowed candidate files and offline tests**. Task ID `P08LIB-001` and four-workstream requires set remain unchanged. Own the limited file-management UI and read-only library API candidate implementation.

Teddy's 2026-11-06 product decision: P08 poster metric means **NAS-local Primary image file exists**, not that every byte can be fully decoded. This explicitly supersedes the former temporary 'all recognized posters UNKNOWN until full decode' candidate workaround; the existence check must still fail closed on unsafe/missing evidence.

## OBJECTIVE

Produce a reviewable, bounded P08 library UI/API candidate with five honest current-holdings metrics and three clear status sections; prove representative offline behavior and keep existing user-data/runtime protections intact.

## APPROVED_SCOPE

- In a verified isolated worktree based on current `ssikgun/missav-dlp-web` `teddy-subtitle-stage11`, edit only P08 candidate source `teddy_library_api.py`, `downloader_runtime_overlay/templates/index.html`, `templates/teddy-library.js`, `templates/teddy-library.css` and existing directly relevant smoke files (e.g. `teddy_library_api_smoke.py`, `teddy_library_ui_smoke.py`, `teddy_file_management_navigation_smoke.py`). Do not rewrite root `templates/index.html` or unrelated source.
- Reuse the existing one-pass bounded NAS inventory, current holdings identity/KO/size semantics and additive `/api/library` response fields. Count valid sibling `DVD-ID.nfo` or legacy `movie.nfo` by bounded regular-file XML + matching movie ID checks; distinguish `VALID/ABSENT/INVALID/UNKNOWN`. Count NAS-local `poster/cover/folder/default/movie` Primary image **file presence** (recognized title-prefix variants and JPEG/PNG/WebP extensions) as `PRESENT/ABSENT/UNKNOWN`: `PRESENT` when a matching safe regular non-symlink file with nonzero size is confirmed by the existing bounded inventory (optionally with existing bounded format-signature evidence); `ABSENT` only for verified missing Primary; `UNKNOWN` when NAS listing/attributes/identity are unavailable or unsafe. This is **file existence**, not proof of image integrity. Do not perform full image decoding, format conversion, new mass SSH/file reads or per-request verification of all image bytes. `thumb.jpg` alone, source `cover_url`, or Jellyfin cached Primary does not qualify.
- Keep full-library summary denominator separate from search-filtered item list. Preserve `ko_present`, unresolved/no-subtitle detail, known/unknown storage bytes, mismatch/UNKNOWN behavior; do not count historical `media_jobs.COMPLETE` as live NAS sidecar presence.
- Build responsive five-card `보유 라이브러리` summary and `라이브러리 DB 현황` containing distinct subtitle, metadata and poster subsections. Keep the present Stage12 pipeline counts visibly separate from current-holdings counts. Preserve existing search/sort/filter/cover preview/playback/download and guarded permanent-delete DOM/handlers, PC/mobile layout.
- Stage9 task process details may be implemented as an optional read-only bounded query layer with injected SQLite path/connection for offline fixtures only; absent media DB (the current production web container has no mount) must report UNKNOWN without breaking library availability. Do not add a new mount or assume a DB-only bind reads WAL coherently.
- Run a small representative existing smoke/fixture set for valid `DVD-ID.nfo`, legacy `movie.nfo`, missing/invalid/conflicting/unsafe/unknown NFO, `poster.webp`, `cover.jpg`, `thumb.jpg`-only, Stage9 DB unavailable, summary count consistency, and UI/playback/delete safeguards. Run `git diff --check`; report actual commands, PASS/FAIL, changed files, constraints and remaining UNKNOWN.
- Preserve implementation candidate/diff in the isolated worktree for review; any canonical source promotion requires separate approval. Important findings may be recorded in existing canonical roadmap/handoff without exposing secrets or private title data.

## PROHIBITED_SCOPE

- No production Docker image build/deploy/recreate/restart or Compose/mount modifications. No Stage9 media DB mount, live DB read/write, NAS/DB/Jellyfin write, new scheduled job, service/timer change, forced library scan, downloads, existing poster/NFO regeneration, media deletion or backup deletion.
- No Stage9 media pipeline/worker code changes, Stage11/Stage12 model/ASR/translation/publication code change, Writer socket/lock/security code change, or common contract/router/task ID change.
- No source promotion or production action based solely on offline smoke PASS. Fail closed on unmatched identity, unsafe symlink/path, ambiguous duplicate sidecars, unbounded resource use or unknown status; never silently turn UNKNOWN into ABSENT.

## ACCEPTANCE_CRITERIA

- Verify canonical repo, branch, HEAD and all four shared workstreams `P08LIB-001` before candidate edits; Stage11 remains independent.
- Only allowed P08 source/related smoke files change in an isolated candidate; default API semantics remain additive and existing client keys unchanged.
- Representative offline cases and existing library navigation/HTML/script smoke pass; unrelated playback/download/permanent-delete protections remain intact; `git diff --check` PASS.
- Report test evidence separately from product status. Actual CT108 build, Stage9 DB job-state mounting, live API/NAS/Jellyfin visual validation and deployment remain NOT_RUN.

## EVIDENCE

- User approved offline implementation and tests directly after P08 read-only Docker and Stage9 host DB/mount checks, latest documented at canonical `c993d0135fd152f714e20406aa6f4eb3fa690fd8`. Earlier P08 shared-route registration `f1759073` Project Governance succeeded, and subsequent source-only preflight results are in `CURRENT_HANDOFF.md`.
- Current host Stage9 DB exists but running web Docker lacks any Stage9 DB mount; Stage9 uses WAL. UI totals must therefore be independent of Stage9 job DB access.

## NEXT_DECISION

Review the offline candidate diff and test results. Only after review/approval may promote source to canonical; Docker build/deployment and any new read-only Stage9 DB mount require further explicit approval and a fresh operational safety preflight. At P08 closeout restore the previous task IDs and routing from `c020a8a9bbf9ac05b34975894edb9dd5d630a275` without erasing history.

## CURRENT TEMPORARY P08 SHARED REGISTRATION — P08LIB-001 (2026-11-06 KST)

Teddy approved a bounded shared registration to prepare P08 library UI work before P04 consolidation. Temporary participants are Governance, Downloader, Discovery Writer Safety, and Stage9 Media; Stage11 is independent. Original assignments at parent `c020a8a9bbf9ac05b34975894edb9dd5d630a275` are preserved and recoverable: Governance INACTIVE/NONE, Downloader+Writer Safety IN_PROGRESS/DLDWS-001 as a pair, Stage9 IN_PROGRESS/STG9MEDIA-001. This temporary transition does not close, cancel or overwrite original approved work/evidence; those task IDs will be restored at explicit P08 closeout.

## OBJECTIVE

Register a consistent shared task for P08 NFO/poster library-status UI and prepare a minimal implementation/verification plan while preserving existing behavior. Own P08 non-subtitle library UI and read-only NAS inventory/API planning.

## APPROVED_SCOPE

- Perform registration-only governance metadata and handoff/roadmap updates; validate all four participants with a single `P08LIB-001` and `REQUIRES_WORKSTREAMS=governance,downloader,discovery-writer-safety,stage9-media`.
- Review canonical Overlay `templates/index.html`, shared library JS/CSS, `teddy_library_api.py`, existing library/Stage12 read-only state, and Stage9 v1.0.9 source-of-truth rules; propose additive summary/status fields and bounded tests.
- Distinguish actual NAS-local NFO XML/movie ID validity and recognized NAS-local Primary files from historical `media_jobs` rows, remote `cover_url` or Jellyfin cached Primary. Count valid legacy `movie.nfo` as well as `DVD-ID.nfo`; `thumb.jpg` alone is not local Primary. Unknown inventory stays UNKNOWN, not false ABSENT.
- Preserve current file-manager search, sort, preview, playback, download and permanent-delete protections; preserve the current Stage12 subtitle processing panel and its different population of records.
- Preserve all current Stage9 scheduled operation, historical task evidence, Stage11 independence and Writer socket lifecycle. Make no production operation as part of registration. Seek separate explicit authorization to change product source, build or deploy.

## PROHIBITED_SCOPE

- No product source edits or test-code edits **in this registration-only phase**. No Docker build/deploy/restart, live API/NAS scan, actual download, Stage9 manual runner/timer/service changes, Stage11 model/subtitle changes, Writer code/socket changes, operational DB/NAS/Jellyfin writes, sidecar regeneration, deletion, cleanup, or backup modifications.
- Do not weaken approved Stage9 local Primary/no-overwrite/Jellyfin separation, Downloader or Writer safeguards, alter any approved contract, or infer an actual media completion count from stale DB job rows.
- Do not advance P04/P05/P06/P07 or treat previous workstream IDs as simultaneously active while this temporary route is registered.

## ACCEPTANCE_CRITERIA

- Router and all four ACTIVE_WORK metadata blocks match `P08LIB-001` and the identical four-workstream requirement; Stage11 S11-WX011 and all contract versions remain unchanged.
- Governance structural and smoke validations PASS; normal fast-forward commit and exact canonical remote SHA/readback PASS.
- Parent `c020a8a9bbf9ac05b34975894edb9dd5d630a275` preserves previous task metadata and historical evidence without deletion; scope and restoration steps are recorded.
- No product code, timers, containers, DB, NAS, Jellyfin or Stage11 source change; implementation/deployment gates remain distinct.

## EVIDENCE

- Teddy explicitly accepted the P08 Downloader+Stage9 shared route after static source/data design proposal `c020a8a9`; original routes anchored at `c020a8a9bbf9ac05b34975894edb9dd5d630a275`.
- Prior one-time `DLDLIB-001` transition demonstrated temporary Governance/Downloader/Writer alignment and later restoration under the existing router. Writer Safety joins solely to maintain previous DLDWS-001 pairing and verify non-interference; it owns no P08 product changes.
- This registration contains no production/runtime evidence. Source audit and proposed design are documented in the handoff and roadmap.

## NEXT_DECISION

After registration is verified, request explicitly scoped approval for offline P08 UI/API source implementation and representative smoke tests. Check actual deployed Docker UI and read-only Stage9 database availability before deciding status integration; ask separately for Docker deployment/live validation. At P08 closeout restore Governance INACTIVE/NONE, Downloader+Writer Safety DLDWS-001 pair, Stage9 STG9MEDIA-001; preserve Stage11 S11-WX011 throughout.

WORKSTREAM: downloader
TASK_ID: DLCDN-001
STATUS: IN_PROGRESS
CONTRACT_VERSION: 1.0.0
REQUIRES_WORKSTREAMS: downloader

## DLDWS-001 FNS-267 POST-DEPLOY JELLYFIN AND MEDIA FILE CHECK — USER CONFIRMED (2026-10-29 KST)

REAL_DOWNLOAD_TO_MP4_TO_NAS=PASS (previously user-observed); JELLYFIN_LIBRARY_AND_PLAYBACK=PASS (subsequently user-confirmed); NAS_POSTER_AND_TITLE_INFORMATION_FILES=OBSERVED_PRESENT (user-confirmed); END_TO_END_FNS_267=PASS (one representative user-observed case); ROLLBACK_EXECUTION=NOT_TESTED; PRODUCT_SOURCE_CHANGED=NO; PRODUCTION_CHANGED_BY_THIS_RECORD=NO.

- The user subsequently confirmed that `FNS-267` played successfully in Jellyfin and that a poster and work/title information files were generated in the NAS folder. Together with the earlier confirmed download, MP4 conversion and NAS storage, the representative real-use sequence is complete for this title.
- These are user-observed results. The exact poster/metadata contents, independent media-file hashes, broader-library correctness and other titles were not separately verified. The independent Stage9 media workstream is not marked complete by this DLDWS-001 observation.
- This is a follow-up evidence update to the earlier deployment entry, where Jellyfin was correctly listed as `NOT_VERIFIED` at that earlier checkpoint. The prior result remains preserved as historical state. No new build, deployment, Stage9/11/12 code change or production data operation occurred while recording this check.

## DLDWS-001 GENERIC IMAGE OPERATIONAL DEPLOYMENT AND FNS-267 VERIFICATION (2026-10-29 KST)

DEPLOY_AUTHORIZATION=USER_APPROVED (2026-10-29 KST); DOCKER_BUILD=PASS (prior CT108 Python 3.10 build); CONFIG_PREFLIGHT=PASS; DEPLOY=PASS; HTTP=PASS; IMAGE_MANIFEST=PASS; SIDECARS_UNCHANGED=PASS; REAL_DOWNLOAD_TO_MP4_TO_NAS=PASS (user-observed FNS-267); JELLYFIN_LIBRARY_AND_PLAYBACK=NOT_VERIFIED; ROLLBACK_EXECUTION=NOT_TESTED; PRODUCTION_CHANGED=YES (approved Downloader image replacement only).

### Confirmed operational evidence

- Canonical source branch: `teddy-subtitle-stage11`. Product source/evidence commit used for build: `af7974b3db43be08b91c8c80b443458a936bfb65`. Generic single-source SHA-256: `a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07`. Previous isolated Docker build on actual CT108 completed, including Python 3.10 real dependencies/import checks and manifest verification; the earlier isolated Codex runner's Docker-socket failure remains a separate historical result.
- Authorized production deployment executed from `root@pve` via Proxmox CT108. Before image replacement: no queued tasks, no MP4 queue JSON entries, no active media processes; 10 existing Compose inputs resolved successfully after using the live `TEDDY_PUBLIC_ORIGIN` and verified Writer socket/directory GID 988 for Compose interpolation. Existing mount layout, group_add, restart policy and declared environment matched the running container. The additional Compose override changed only `services.missav-dlp-web.image` in the rendered configuration.
- Previous operating image: `sha256:68767fbbf26ccf7b0a2a2ef540b1ee5f5c4ad4b16c8c0897afe03bd18a372fc3` (`missav-dlp-web:dldws001-20261029-buildonly-v1`). Newly deployed operating image: `sha256:ba31ba9cfcc481dc1f658312a3155a3496856008ff4d52f5a652de0766fd0dbe` (`missav-dlp-web:dldws001-20261029-generic-buildonly-v1`). The command returned `DEPLOY=PASS`, `HTTP=PASS`, `MANIFEST=PASS`, `SIDECARS_UNCHANGED=PASS`, and `ROLLBACK_IMAGE=PRESERVED`. Gluetun and both Selkies containers were not recreated by this deployment.
- Deployment recovery metadata and image-only override retained under `/opt/missav-dlp-web/backups/dldws001-generic-deploy-20261029-v1/`. The old image was preserved, but rollback was not invoked, so rollback success is not claimed.
- Post-deployment real-use observation reported directly by the user: `FNS-267` downloaded successfully, MP4 conversion completed, and the final MP4 was stored on NAS. This is one observed representative end-to-end download/storage check; no independent NAS checksum, Jellyfin library discovery, or Jellyfin playback check was supplied.

### Boundaries and next decision

- `DLDWS-001` remains `IN_PROGRESS` jointly under `downloader,discovery-writer-safety`, with both contracts at v1.0.0. This is a record of the separately user-authorized operational deployment and result, not a new product-code/design approval. Historical entries saying `DEPLOY=NOT_RUN` remain valid for their earlier checkpoints only.
- No further image rebuild, redeploy, source change, cleanup, NAS mutation or Stage9/11/12 work is authorized by this record. Optional next check: confirm Jellyfin discovers and plays FNS-267 without changing media; if not performed, retain `JELLYFIN=NOT_VERIFIED`.

## DLDWS-001 CANONICAL PRODUCT PROMOTION — REMOTE READBACK PASS (2026-10-28 KST)

CANONICAL_PRODUCT_PROMOTION=PASS; NORMAL_FAST_FORWARD=PASS; REMOTE_READBACK=PASS; PRODUCT_FILE_HASHES=15/15 PASS; PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN.

- Promotion commit: `53a156289b40b91e9d109f95f34fefc9958ec19c`.
- Readback remote branch: `teddy-subtitle-stage11`; fetched HEAD and `git ls-remote` both returned the promotion commit SHA above. All 15 promoted product files matched the immutable candidate manifest SHA-256 `a8413545d96eda73eeeed346393e7d8179f4c3516f1e68ef6fcca1de33f3bf29`.
- The promotion commit contains exactly 18 files: the 15 candidate product files plus both paired DLDWS-001 ACTIVE_WORK files and `CURRENT_HANDOFF.md`. No Stage9/11/12 product source was changed.
- DLDWS-001 remains `IN_PROGRESS` in `downloader,discovery-writer-safety`; contracts and router are unchanged. Production Downloader remains on its original image and running state. Operational deployment needs separate approval.
- The exact verified candidate's `downloader_runtime_overlay/teddy_mp4_queue.py` retains one blank line at EOF, so the full promotion-commit `git diff --check` reports that single warning. The file was not normalized because that would violate the exact candidate/image hash; the other 17 changed paths pass the whitespace check.

## DLDWS-001 EXECUTION RESULT — EXISTING IMAGE REMAINING VALIDATION (2026-10-28 KST)

AUTHORIZATION=PASS; RUNNER_PREFLIGHT=PASS; RUNNER_IMPORT_FIX=PASS; EXISTING_IMAGE_ID=PASS; CANDIDATE_INTEGRITY=PASS; PREVIOUS_38_TESTS=PASS (historical evidence only); REMAINING_GATE_B=PASS; STAGE9_11_12_BOUNDARY=PASS; DOWNLOADER_REGRESSION=PASS; CANONICAL_PRODUCT_PROMOTION=CONDITIONAL_PASS (normal fast-forward and remote file readback pending); PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

### Evidence and test separation

- The exact image/tag remained `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31` / `dldws001-activation-final:20261028-qkoxk08c`. Candidate manifest SHA-256 `a8413545d96eda73eeeed346393e7d8179f4c3516f1e68ef6fcca1de33f3bf29`; all 15 candidate files, 47 original evidence entries, and 10 prior revalidation entries matched their manifests. Historical Writer safety 3/3, Python 3.10.22 build, final image source check, and previous 38 new unit cases remain historical PASS and were not rerun.
- Original failing `gate_b.py` and log remained unchanged. A new runner copied only its unrun checks. The first attempt stopped at a missing fixture import before assertions. The second attempt newly passed normal download admission and durable task save, then stopped on a missing `q` alias before the next assertion. Both were execution-wrapper issues. The resumed runner added the required imports, excluded the newly passed admission test, and passed the remaining checks. No product assertion failed.
- Preflight verified Python syntax, imports/aliases, referenced functions, selected test names and exclusion of Gate A, startup 10, atomic-save 13, NAS no-clobber 14, concurrency, prior 38, and the newly passed normal-admission check. Test container: exact existing image, network none, read-only root, 2GiB `/tmp`, 768MiB memory, 1 CPU, 128 PIDs, only read-only synthetic fixtures mounted. After writing/fsyncing 64KiB, `/tmp` free space was 2,147,418,112 bytes; the unchanged product reserve floor is 536,870,912 bytes. All disposable containers were removed. Production Downloader container ID/image/status/start time matched the read-only baseline afterward.
- Newly completed Gate B: normal admission and durable state save PASS (one run; excluded thereafter); legacy TS MP4 journal binding plus source/fragment preservation PASS; existing synthetic HLS-to-queue integration under a mock remux child PASS; HLS crash-attempt journal recovery and source-segment preservation PASS; library API 252 titles HTTP 200 and 501 titles HTTP 503 PASS; Library UI shell and File Management navigation smokes PASS.
- Newly completed Gate C: final image source hashes PASS for 14 runtime files and 305 Stage9/11/12 files; Writer source hash `709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d` matches the preserved activation-only image. Existing Writer activation safety 3/3 was reused, not rerun. Stage9 generic `--skip-media` versus dedicated runner smoke PASS. Stage11 four model-free input/sidecar/readback/completion tests PASS. Stage12 four synthetic provenance/no-overwrite functions PASS. These checks do not claim ASR, translation, or subtitle product-quality PASS.
- No image build/retag, production service change, actual download/remux, NAS/Jellyfin/DB write, Writer socket/systemd operation, model execution, or real subtitle publication occurred.

### Product promotion candidate

The exact previously verified 15-file candidate was copied into fresh worktree `/tmp/dldws001-promotion-20261028-5ic_hg6r`; every copied file matched its candidate manifest. The Dockerfile change is limited to the existing Writer activation smoke plus the final nine-module/template Downloader overlay copy/hash/compile step. No Stage9/11/12 product source is in the candidate. The canonical promotion is conditional on the following normal fast-forward and remote file-level readback; if either differs, stop without force or merge. Full `git diff --cached --check` reports one blank line at EOF in the exact candidate `downloader_runtime_overlay/teddy_mp4_queue.py`; its bytes are part of the verified image/candidate and were intentionally not normalized. The remaining 17 staged paths pass the path-excluded whitespace check.

Next decision: finish the already authorized normal fast-forward promotion and verify every promoted file hash. Operational image deployment remains separate approval.


## CURRENT USER APPROVAL — DLDWS-001 REMAINING VALIDATION RESUMPTION (2026-10-28 KST)

### OBJECTIVE AND SUPERSESSION

Reuse the exact existing verified image and candidate, run only unexecuted Gate B checks and then Gate C, and conditionally promote the previously approved candidate if every mandatory gate passes. This approval explicitly supersedes the prior narrow restriction allowing only four standard-library imports. It does not authorize product-code, test-assertion, Writer-design, or image changes.

### APPROVED_SCOPE

- Register this same decision in both paired ACTIVE_WORK files and canonical CURRENT_HANDOFF. Run governance and diff checks, normal fast-forward, and exact remote readback before validation. Base SHA: 19a21f3e66cd5187ed0121f92bb0c65c7e880732. Keep task DLDWS-001, the two IN_PROGRESS workstreams, their 1.0.0 contracts, router and all other workstream states unchanged.
- In a new isolated directory, preserve the original gate_b.py and failure logs unchanged. Build a runner that invokes only still-unexecuted checks, with required standard-library imports `ast`, `queue`, `uuid`, `threading`, `json`, and `hashlib`; any additional required standard-library import may be added only with a documented source reference. Do not run the original wrapper end-to-end.
- Before tests, check runner syntax, imports and referenced names; print the exact execution list; prove previously passing startup (10), atomic-save (13), NAS no-clobber (14), concurrency, Gate A, and prior 38 unit cases are excluded. Verify existing image ID `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`, candidate manifest SHA-256 `a8413545d96eda73eeeed346393e7d8179f4c3516f1e68ef6fcca1de33f3bf29`, preserved evidence, and host/test resources read-only.
- Reuse the exact existing image without rebuild/retag. Test only with network none, read-only container root, 2GiB synthetic `/tmp`, no operational mounts/sockets/DB/NAS, bounded CPU/memory/time, and remove the disposable container afterward. Keep the 512MiB product reserve unchanged and verify actual available fixture space remains above it.
- Gate B: run only unexecuted normal download admission/state persistence; synthetic HLS/legacy-TS-to-queue/journal and source/fragment preservation; library-500 API/UI; and any other previously planned mandatory item proven not to have run. Do not repeat any previous PASS test. Stop on any real product assertion failure; do not modify product or tests.
- Gate C only after Gate B PASS: minimal isolated Writer systemd-socket/client interface; Stage9 generic/dedicated runner separation; task/result-path/SHA contract; Stage11 input/sidecar; Stage12 provenance/no-overwrite; and expected Stage9/11/12 source hashes. Use existing synthetic/offline checks only; no real media, NAS, Jellyfin, model, or subtitle work.
- If and only if image/candidate/evidence, previous PASS evidence, remaining Gate B, Gate C, governance/scope and latest-remote checks all PASS, promote only the exact already approved Writer activation-only source/smokes, nine Downloader overlay Python files/template, unchanged minimal Dockerfile integration/hash manifest, and required source/result documents in a fresh isolated Git worktree. Verify remote SHA and each changed file's SHA-256. On any FAIL/UNKNOWN, do not promote product files; record only actual results.

### PROHIBITED_SCOPE

No repetition of any previously passed check; no product-code, Writer implementation/design, test assertion/fixture-meaning, Dockerfile, image, or safety-reserve change; no image build/retag; no operational Docker/Writer/systemd change; no real download/remux/NAS/Jellyfin/media/model/subtitle operation; no production task/queue/DB/data write; no Stage9/11/12 source/service/timer change; no evidence/candidate overwrite; no contract/router/task-ID change; no deployment; no unapproved follow-up after a new failure.

### ACCEPTANCE_CRITERIA

- Runner preflight passes and the explicit execution list contains only unexecuted checks.
- Existing image, candidate and prior evidence hashes match; historical results remain distinguished from new runs.
- Remaining Gate B passes; Gate C runs only after B and passes without overstating subtitle quality.
- Conditional product promotion and file-level remote readback occur only if every mandatory gate passes; otherwise product promotion remains BLOCKED/NOT_RUN.
- `PRODUCTION_CHANGED=NO`; `DEPLOY=NOT_RUN`; all routes, contracts and task IDs remain unchanged.

### NEXT_DECISION

If all gates pass, promote the exact approved candidate from a new clean worktree and report remote SHA/file hashes. If any preflight or test fails or is unknown, stop, preserve artifacts, document the cause, and request a separate decision before continuing. Production deployment remains separate.


## CURRENT USER APPROVAL — DLDWS-001 RUNNER IMPORT FIX AND REMAINING VALIDATION (2026-10-28 KST)

### OBJECTIVE

Reuse the exact existing verified isolated image and product candidate; repair only a new copy of the prior orchestration runner by adding the approved standard-library imports, then execute only the not-yet-run Gate B checks and, if they pass, Gate C. Conditionally promote only the exact previously approved candidate if every gate passes. No product edit, assertion change, image rebuild, design review, or production deployment is authorized.

### APPROVED_SCOPE

- Register this same approval in both DLDWS-001 ACTIVE_WORK files and canonical CURRENT_HANDOFF; run selected-workstream governance validation and git diff checks, then normal fast-forward and exact remote readback before validation.
- Reconfirm image ID sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31, candidate manifest SHA-256 a8413545d96eda73eeeed346393e7d8179f4c3516f1e68ef6fcca1de33f3bf29, and referenced historical PASS evidence read-only. Preserve prior failure logs and all evidence unchanged.
- In a new isolated copy of gate_b.py, add only the approved Python standard-library imports `ast`, `queue`, `uuid`, and `threading`. Before test execution, run a syntax check and verify those imports. Keep the original wrapper and failure log intact. Do not change test code, assertions, fixtures, product files, image, or safety reserve.
- Reuse only the existing image and the previously verified network-none, production-unmounted test environment with 2GiB tmpfs, bounded resources, and synthetic fixtures. Verify actual available space remains safely above the unchanged 512MiB floor after fixture allocation.
- Do not repeat any previously passed tests. Execute only the remaining normal-admission, HLS/legacy-TS queue/journal and source-preservation, library-500/API/UI, and other previously unrun mandatory Gate B checks. Run Gate C only if Gate B passes: minimal isolated Writer activation/client protocol, Stage9 runner separation, task/result/hash, Stage11 input/sidecar, Stage12 provenance/no-overwrite, and expected Stage9/11/12 source-hash checks.
- If all mandatory checks and scope/governance/latest-remote checks pass, promote only the exact previously approved candidate in a fresh isolated Git worktree: Writer activation-only source/smokes, nine Downloader overlay Python files and template, unchanged minimal Dockerfile integration/hash manifest, and required result/source provenance documents. Read back remote HEAD and each promoted file hash. If any gate fails or is unknown, do not promote product code; record only actual outcomes.

### PROHIBITED_SCOPE

No repeat of prior PASS tests; no product/test assertion/fixture-semantic/Dockerfile/Writer changes; no image rebuild, retag, or replacement; no Writer service/socket/systemd or operating Downloader change; no actual download, conversion, NAS/Jellyfin/media/model/subtitle operation; no operational state, DB, queue, or data mutation; no Stage9/11/12 source/service/timer change; no safety-reserve reduction or check bypass; no protected candidate/evidence alteration; no contract/router/task-ID change; no deployment; no further correction or retry after a new failure without separate approval.

### ACCEPTANCE_CRITERIA

- Existing image identity and candidate manifest match; historical Writer/build/final-image evidence remains valid and distinct from current-run results.
- Runner import-only syntax/import preflight passes before executing any remaining Gate B checks.
- Remaining Gate B passes without repeating prior PASS checks; Gate C passes only after Gate B.
- Conditional product promotion occurs only after every required gate passes and remote fast-forward/readback verifies all files; otherwise product promotion is NOT_RUN/BLOCKED with the exact reason.
- PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN; DLDWS-001, both selected workstreams, contracts, router, and other workstream states remain unchanged.

### NEXT_DECISION

If all gates pass, complete the already approved exact-candidate canonical promotion and report its remote SHA. If any test or preflight fails, stop immediately, preserve all artifacts, document actual outcomes, and request a new decision before further execution. Production deployment remains a separate approval.


## DLDWS-001 EXISTING IMAGE REVALIDATION — RUNNER ERROR / PROMOTION BLOCKED (2026-10-28 KST)

AUTHORIZATION=PASS; EXISTING_IMAGE_ID=PASS; CANDIDATE_INTEGRITY=PASS; FIXTURE_CAPACITY=PASS; FAILED_REGRESSION_RERUN=PASS; DOWNLOADER_REGRESSION=INCOMPLETE; WRITER_SAFETY=PASS (historical evidence reverified); PYTHON310_BUILD=PASS (historical evidence reverified); FINAL_IMAGE_SOURCE_MATCH=PASS (same image and historical hash evidence reverified); STAGE9_11_12_BOUNDARY=INCOMPLETE; CANONICAL_PRODUCT_PROMOTION=BLOCKED; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

### Evidence and actual results

- Approval 9374e5d09ec986370d2458fbee788ee996fbbea1 was normally fast-forwarded/read back before validation; preflight canonical 887ca3bf636b24327c799814d19e9e5fb70c2679 matched remote. Old evidence manifest c5748d1e933574754f85dc3c5fdd91c5bbe90374c4bdaa4e884df77e0482d36a and candidate manifest a8413545d96eda73eeeed346393e7d8179f4c3516f1e68ef6fcca1de33f3bf29 and all entries passed recheck. Existing image tag and ID both exactly sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31. Historical Writer safety 3/3, Python3.10.22 build and final-image source checks revalidated from unchanged evidence, not rerun. Historical failed regression retained.
- Host memory available 4,350,000,128 bytes, total 10GiB; cgroup memory.max=max. Each disposable image container used network none, read-only root, no production mounts, 2GiB tmpfs, 768MiB memory+swap cap, CPU 1 and PID128. Following 64KiB fixture allocation/fsync, /tmp total 2,147,483,648 bytes and available 2,147,418,112 bytes; unchanged 512MiB reserve fully respected. Containers removed after execution.
- Gate A: exact previously failed test_late_postprocessor_failure_does_not_rewrite_job PASS 1/1. Unchanged test assertions verify the injected postprocessor was reached, result held, and source/job evidence preserved. Previous 12 startup PASS cases cited separately, not repeated.
- Gate B: remaining startup cases 10/10 PASS; existing atomic save/failure tests 13/13 PASS; NAS SHA/no-clobber synthetic tests 14/14 PASS; multiprocess global MP4 maximum 1 and download limit 4 PASS. Newly executed unittest cases: 38 PASS / 0 FAIL including Gate A, plus concurrency checks PASS.
- Gate B execution did NOT complete: the assistant-written orchestration wrapper omitted standard library imports. At gate_b.py:26 the normal-admission setup raised NameError: name 'ast' is not defined; the subsequent copied fixture code also requires queue, uuid and threading. This is an execution-wrapper error, not a product assertion failure. Normal admission, legacy TS linkage, final library/API/UI fixtures and Stage9/11/12 dynamic boundaries remain NOT_RUN. No new test or product code changed, no repeat or fix after error, no product promotion.
- New root-owned evidence /opt/missav-dlp-web/source-evidence/dldws001-final-revalidate-20261028-2dwvwi1a retains original execution logs, wrapper, results and baseline/postcheck. RESULT.md SHA-256 35d5d764fbab55016a1a8f516ba78556c757052e0ba2b01495d624eacf660efb; evidence-sha256.json SHA-256 b7202bed45a64ff45d60b10b2b0a1bc11c62c927ad36b47d78f2ca227d43d35e. Old candidate/image/evidence unchanged. Operating Downloader image/PID/started/running and Writer service/socket state/config match baseline; no production data or service modification.

### Next decision

Current user instructions require stopping after a failed test execution without further correction/repetition. Separately authorize correction ONLY of the orchestration wrapper imports ast, queue, uuid and threading in a new copy, then run the remaining unexecuted Gate B cases and Gate C using this same verified image and sufficient isolated /tmp; do not repeat passed cases, change product/assertions/reserve, rebuild/retag or revisit settled Writer design. Conditional promotion only after all gates pass and remote/contract checks; any subsequent failure stops. Production deployment remains separately authorized. DLDWS-001 IN_PROGRESS, required pair and all routes/contracts/history/backup obligations unchanged. Only these paired ACTIVE_WORK and canonical handoff documents are committed.

## CURRENT USER APPROVAL — DLDWS-001 EXISTING IMAGE FINAL VALIDATION (2026-10-28)

### OBJECTIVE

Reuse the existing verified Python 3.10 image and exact product candidate, correct only the isolated fixture storage capacity, complete remaining mandatory regression/boundary checks and conditionally promote the verified candidate. Writer systemd-socket-only design remains final; no direct-mode redesign. DLDWS-001 IN_PROGRESS, downloader,discovery-writer-safety, contract versions 1.0.0. Registration base 887ca3bf636b24327c799814d19e9e5fb70c2679; no routing/contract/task change.

### APPROVED_SCOPE

- Register this identical approval in both ACTIVE_WORK files and canonical handoff, run governance/diff checks, normal fast-forward and exact remote readback before validation. Verify protected image sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31, exact tag, candidate-products manifest SHA a8413545d96eda73eeeed346393e7d8179f4c3516f1e68ef6fcca1de33f3bf29, source and historical Writer/build/final-image evidence. Preserve previous failure and all existing evidence without mutation; use new isolated evidence and current-base product worktree only.
- Check actual host memory/container limits and availability before providing a small synthetic fixture filesystem, preferably 2GiB tmpfs, without pressure or production mounts. Verify actual free bytes after fixture allocation exceed the unchanged 512MiB safety floor with margin. Use unique disposable network-none test container, resource/time limits, no operational mounts. No image rebuild/retag or product/test assertion/config/guard change.
- Gate A: rerun ONLY test_late_postprocessor_failure_does_not_rewrite_job with unchanged assertion/source and sufficient storage; record free space, reach of injected postprocessor, held result and preserved job/source. On FAIL stop remaining validation and product promotion, retain evidence; do not repair/repeat without explicit approval.
- Gate B after A PASS: reuse exactly the remaining 10 prior-unexecuted startup cases, existing 13 atomic-save and 14 mocked NAS no-clobber cases, 4 download/1 global MP4, journal/recovery, HLS/legacy TS/fragment and library500 API/UI fixtures. Cite prior 12 startup PASS without needlessly repeating. Synthetic only; no real download/remux/NAS operations.
- Gate C after B PASS: minimally verify Writer client/activation protocol, Stage9 generic/dedicated runner separation, task/local-result/hash fields, Stage11 input/sidecar boundary, Stage12 provenance/no-overwrite and expected unchanged Stage9/11/12 source hashes. No real stage/model/subtitle/media operations or untested quality PASS.
- ONLY IF existing image/candidate/provenance, historical Writer/build/source evidence, A/B/C, scope/governance and exact latest remote fast-forward ALL PASS, promote exact preserved Writer lifecycle/smokes, nine Downloader modules/template, unchanged candidate Dockerfile and hash manifest plus necessary source provenance/results from a new isolated current-base Git tree. Verify remote HEAD and every promoted file hash. On FAIL/UNKNOWN, publish only actual result documentation; no product promotion.

### PROHIBITED_SCOPE

No image build/retag/overwrite, Writer service/socket/systemd modification/restart, operating Downloader container/deploy/restart, product code/test assertion/Dockerfile/Writer implementation edits beyond exact candidate promotion, safety reserve changes/bypass, real download/retry/remux, operating tasks/queue/DB/NAS/Jellyfin/media/subtitle mutation, Stage9/11/12 code/model/service/timer modification, protected candidate/evidence/dirty tree alteration, secrets in Git, test repair/repetition after failure without approval, broad refactor/new workstream/router/contract change or operating deployment.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Report authorization, image identity, candidate integrity, actual post-allocation fixture capacity, failed-case rerun, remaining Downloader/stage boundaries, historical Writer/build/final source evidence, conditional promotion and production invariance separately. Preserve historic failure rather than reclassifying it. SOURCE POLICY IS SYSTEMD-SOCKET ONLY; no renewed design decision needed. If any gate fails or is unknown, stop and record cause. Production deployment requires separate explicit approval and fresh maintenance/replay/rollback checks. PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

## DLDWS-001 ACTIVATION-ONLY RESULT — WRITER/BUILD PASS; FIXTURE CAPACITY FAIL (2026-10-28 KST)

DESIGN_DECISION_REGISTERED=PASS; WRITER_ACTIVATION_DESIGN=PASS; WRITER_ACTIVE_SOCKET_PROTECTION=PASS; WRITER_RESTART_RECOVERY=PASS; WRITER_PROTOCOL_DB_COMPATIBILITY=PASS; WRITER_SMOKE=PASS; PYTHON310_BUILD=PASS; FINAL_IMAGE_SOURCE_MATCH=PASS; DOWNLOADER_REGRESSION=FAIL; STAGE9_11_12_BOUNDARY=INCOMPLETE; CANONICAL_PRODUCT_PROMOTION=BLOCKED; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

### Actual source, tests and build

- Final decision registration 172d1576ac39e33f19ef13cf5ec700751a21d413 was normally fast-forwarded and read back BEFORE products. It explicitly supersedes prior direct-mode retention/automatic stale recovery conditions. The activation-only design is settled, not a remaining blocker. Common/domain contract versions, router/IDs remain unchanged; old records retained historically.
- New isolated tree /tmp/dldws001-activation-final-20261028-yq1b_k2t. Writer source exactly matches the operating immutable release SHA-256 709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d; only lifecycle/serve/CLI changed versus canonical, with validator/frame/handler/DB-provenance/client ASTs unchanged. Official serve rejects no-flag/direct calls; inherited FD use/descriptor-only close preserved; existing-path helper never unlinks. No operating source/service/socket/systemd mutation.
- Reused operating-integration smoke source /tmp/dldws001-integration-20261019/context: teddy_library_discovery_writer_smoke.py SHA 88910bdb30ae3c1f028e9b20021c4d4d0d63ed0f36e8c18f748b58a422d729ce and teddy_library_discovery_writer_socket_activation_smoke.py SHA 01601f82612a496dfab05b43541f2ccacf20693f23470b2b5130862ee2d1562b. Replaced retired direct positive recovery with explicit refusal/path preservation; retained protocol/DB/replay/type/symlink/owner/parent boundaries and identity-collision replacement/connectivity. Activation smoke covers bad FD/env/mode, metadata, graceful close and two forced child restarts under retained owner listener. Historical direct unsafe-unlink case retained and explicitly injected as a negative control: actual path unlink detected. No assertion weakened or test omitted to manufacture PASS.
- Actual Python3.10.22 preflight in digest-based, network-none/read-only container: two existing Writer suites plus historical unsafe-unlink negative control = 3 PASS / 0 FAIL. Host Python prerequisite lacked stdlib socket and was not used/repaired; actual tests used complete Python3.10 Docker base. All five Writer gates PASS BEFORE full build.
- Exactly ONE full build PASS. Unique image tag dldws001-activation-final:20261028-qkoxk08c; ID sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31. Existing 21 ordered source patches/static/PWA/final verifier unchanged, approved Downloader overlay applied last once. Minimal Dockerfile also executes the activation smoke immediately after existing Writer smoke; both executed freshly and passed, not skipped/cached. Final overlay hash/compile PASS.
- Final image separately confirmed 14 runtime source hashes (9 Downloader modules/template, unchanged library and Writer/two smokes), 305 canonical teddy_discovery_ source/smoke hashes, Python3.10 imports and MAX_TITLES=500. Health-only bootstrap exited before data/cleanup/workers. Actual final hash list: permanent evidence/final-image-source-sha256.json; full image source PASS does not imply runtime/product/quality PASS.
- Mandatory startup regression stopped after 13 cases: 12 PASS, 1 FAIL. test_late_postprocessor_failure_does_not_rewrite_job expected held, actual blocked. Remaining 10 startup, 13 atomic-save, 14 NAS no-clobber, concurrency/legacy-TS, final library/UI and Stage9/11/12 dynamic boundary checks NOT_RUN. Stage source bytes are unchanged but full connection-boundary gate remains INCOMPLETE. No product promotion after this failure.

### Confirmed fixture configuration error and minimum next step

The validation container was configured with /tmp tmpfs size=512m, equal to the unchanged safety DEFAULT_RESERVE_FLOOR=512MiB. Fixture allocation necessarily leaves less free space than that floor, so _run_one's storage check returns blocked BEFORE the intended postprocessor fixture executes. This was an avoidable validation-environment setup error, not an established production regression. Safety guards and test expectations are unchanged. Per the mandatory-failure stop instruction, no rerun, product repair or further test execution followed.

Minimum next step: separately authorize rerunning the SAME regression and remaining gates against the EXISTING image with fixture free space above the unchanged reserve (e.g. 2GiB tmpfs with suitable resource limits for tiny synthetic files). No new Writer design approval, product change, reserve bypass or image rebuild is needed to address this setup error; any genuine subsequent failure still stops promotion. All remaining gates must pass before product commit/push. Future operating deployment additionally needs explicit approval and fresh maintenance/replay/rollback checks.

### Preservation and unchanged operation

Old phase2/lifecycle manifests and originals reverified. New root-owned evidence /opt/missav-dlp-web/source-evidence/dldws001-activation-final-20261028-qkoxk08c contains candidate-products/, candidate-products-sha256.json (SHA a8413545d96eda73eeeed346393e7d8179f4c3516f1e68ef6fcca1de33f3bf29), exact product diff, source hashes, build inputs/package versions, preflight/final logs and fixtures, and RESULT.md (SHA e4f2a6d9132827419be6da423d582dec74ead66f7fc6e21f10696de207326e32). evidence-sha256.json SHA c5748d1e933574754f85dc3c5fdd91c5bbe90374c4bdaa4e884df77e0482d36a. Floating base/uv/SpoofDPI/apt/package references were recorded, not refactored/pinned; future byte-identical image reproduction is not certified.

Post-test read-only production Writer PID/state/ExecStart, socket identity/mode/owner, Downloader image/full state/PID/StartedAt exactly match preflight. No production network/volume connection, data/NAS/Jellyfin/model/stage operation or operating restart/deploy. Old candidates/releases/evidence untouched. New image/cache retained; test containers auto-removed. Only these paired ACTIVE_WORK and canonical handoff documents are committed; candidate products remain isolated/unpromoted. DLDWS-001 IN_PROGRESS, all routes/contracts, Stage9/11/12 code and original DLDWS/backup history preserved.

## FINAL USER DESIGN APPROVAL — DLDWS-001 SYSTEMD-SOCKET ONLY / PHASE 2 (2026-10-28)

### OBJECTIVE AND SUPERSESSION

Discovery Writer service is SYSTEMD SOCKET ACTIVATION ONLY. systemd creates/owns/activates/manages the socket; Writer adopts the inherited FD and never automatically unlinks its pathname. Direct-mode service startup and automatic stale socket cleanup are retired; uncertain state fails closed. This explicit final user decision SUPERSEDES prior requirements to retain direct-mode startup/automatic stale recovery and prior stop gates requiring another direct-vs-activation decision. Those historical records remain unchanged as evidence, not continuing mode requirements. Preserve client protocol, DB/provenance, paths, permissions and replay. Contract safety goals remain applicable; versions and common contract/router are unchanged. DLDWS-001 IN_PROGRESS, downloader,discovery-writer-safety, contracts 1.0.0; registration base d36671a81a19fb6e57ede032e21e16ce4ba48c85.

### APPROVED_SCOPE

- Register this identical decision in both ACTIVE_WORK files and handoff; pass governance/diff and normal fast-forward/readback before products. Read-only recheck actual immutable operating Writer 709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d, active configuration and existing B-option/canonical/failure/lifecycle and Downloader manifest evidence; preserve all original candidates/releases/logs.
- In a NEW isolated worktree, minimally integrate the complete operating activation-only lifecycle, not the unsafe B-option helper or failed race-fix. Official serve requires --systemd-socket and rejects direct calls; retain inherited FD identity/count/type/path/permission validation and descriptor ownership/close semantics. Any reachable unsupported cleanup must fail closed with no unlink. Preserve unmodified protocol/DB/client bodies; no new architecture/framework/refactor.
- Minimally adapt existing Writer smokes to the new official contract. Retired direct-mode positive tests are replaced by safe rejection/no-deletion assertions, not skipped or labeled successful recovery. Reuse existing activation and strengthened synthetic cases: valid FD, bad FD/env/mode/path/type/symlink/regular-file rejection, metadata, active/collision protection, systemd-owned stale recovery, listener stop/restart/health, DB/provenance/replay and socket lifetime after Writer exit. Preserve historical direct unsafe-unlink failure and trustworthy negative controls. Synthetic files/sockets/DB only. On failed required test, stop without expanding a test framework or making unrelated fixes.
- Only after WRITER_ACTIVATION_DESIGN, ACTIVE_SOCKET_PROTECTION, RESTART_RECOVERY, PROTOCOL_DB_COMPATIBILITY and SMOKE PASS with production unchanged: reverify approved Downloader overlay/provenance, build ONE unique isolated Python3.10 image keeping all 21 ordered source patches and FINAL overlay. Verify final 9 Python/template/library500 hashes/import, admission/state saving/failure/restart/journal, 4-download/1-global-MP4, HLS/legacy TS/input/fragment preservation, mocked NAS SHA/no-clobber and unchanged Writer/Stage9/11/12 boundary contracts. No actual stage/model/media operation; old PASS is never a current-run PASS.
- ONLY if all Writer/target-image/final-source/Downloader/stage-boundary/scope/governance/latest-remote fast-forward gates PASS: promote minimal verified Writer lifecycle/smokes, approved Downloader overlay/hash manifest, minimal Dockerfile and necessary provenance/build validation material, plus the three result documents from isolated tree. Verify remote HEAD and file hashes. If any mandatory gate FAIL/UNKNOWN, publish no product code and document actual cause only. No unapproved fixes/repeated builds.

### PROHIBITED_SCOPE

No operating Writer service/socket/systemd/Python change or restart, operating Docker build/stop/replacement/restart/deploy/Compose or tag change, production network/volume attachment, operating tasks/queue/DB/settings/NAS/Jellyfin/media/subtitle writes, real download/retry/remux/ASR/Hermes/subtitle execution, Stage9/11/12 product/model/service/timer change, protected tree/release/candidate/evidence alteration, secrets in Git, test exclusion/bypass/weakened assertions/failed-to-PASS reclassification, broad refactor/new features or unauthorized task/contract/router changes. Preserve DLDWS history, backups, concurrency 4/1 and separate stage design/quality boundaries.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Report design registration, actual Writer activation/protection/recovery/protocol/smoke, Python3.10 build, final hashes/regressions/stage boundaries and conditional promotion separately. Record selected operating source SHA, exact files/diffs/tests, recovery semantics under systemd ownership, image/build inputs and remote readback. All gates must pass for promotion; failures preserve originals and require only an exact cause/minimum next decision. Do not reopen superseded direct-mode policy as a blocker. PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN. Any operating deployment requires separate approval and fresh maintenance/replay/rollback checks after source promotion.

## DLDWS-001 WRITER LIFECYCLE RESULT — DIRECT/ACTIVATION DECISION REQUIRED (2026-10-28 KST)

WRITER_CANDIDATE_PROVENANCE=PASS; WRITER_DESIGN_COMPATIBILITY=REVIEW_REQUIRED; WRITER_SAFETY=INCOMPLETE; WRITER_STALE_RECOVERY=INCOMPLETE; WRITER_SMOKE=NOT_RUN; PYTHON310_BUILD=NOT_RUN; FINAL_IMAGE_SOURCE_MATCH=NOT_RUN; DOWNLOADER_REGRESSION=INCOMPLETE; STAGE9_11_12_BOUNDARY=INCOMPLETE; CANONICAL_PRODUCT_PROMOTION=BLOCKED; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

### Actual comparison and current operation

- Approval commit 56ec7c1fba45f1b3a728d55b59a428535d6b63e2 was normally fast-forwarded/read back before comparison. Preflight canonical 38cfeacaabbbfd2981635de4404509be35aebe37 matched remote. Reverified all 2399 prior phase2 preserved files under manifest e683cba4b2e8a87ddd009901cb93773a563259596a7ef2bf925cc93798a772de and all previous Writer review entries under manifest 4a19a4f945966da15d232262b1db5d0fd8a0e62cac8bdc2ecc8cf5513fb99d26. Old candidates/releases/evidence untouched.
- Canonical Writer SHA-256 8898087c4830a6e2729c5593377224a9cfa518147aa0ec40bdc554cba392410e: direct serve/automatic stale unlink, no inherited-listener support; exact previously demonstrated active-replacement unlink source. Historical collision summary/full log hashes and failed-race-fix evidence were rechecked, not rerun.
- Exact B-option commit b0831048b3788b9a86a180f040b0152145a079c7 was read from the original Git object store without editing its worktree. Writer SHA-256 365283b48fc4bf0d9556d9896cd1f71f7cf3157e44fcfaffafbf2a5c6d00b66e: service serve requires --systemd-socket/FD3, but unsafe legacy direct-cleanup helper remains. Its prior legacy/activation PASS is not proof that its direct helper passes mandatory collision safety.
- Actual immutable operating Writer SHA-256 709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d: activation-only service startup, explicit descriptor-only close; _prepare_socket_parent refuses existing socket paths including stale rather than unlinking. This differs from both B-option and canonical. All six immutable release files match the preserved package manifest in this read-only recheck.
- Failed direct race-fix SHA-256 b8f6f638231bb13bb8dabcb5a3bb28907d515985c3ab8d17109cb801311c5c55: refuses stale unlink; preserved active/collision PASS but stale recovery FAIL, not a completed solution. Historical summary SHA d7a7adee3ddc2570e5b770904304bb1947e05388a4286fb1334602cac0ce45d4 reverified.
- All four variants' protocol validator, frame reader, request handler, DB/provenance engine and UnixSocketDiscoveryWriterClient ASTs match. Exact variant diffs/hashes and canonical/B-option/strengthened/activation smokes are separately captured. No smoke assertion changed; prior unsafe-unlink negative control remains mandatory, not skipped or relabeled.
- Actual current service is active/running PID 53232 and ExecStart uses the immutable 709999... source with --systemd-socket. Actual socket UID0/GID988/mode0660; unit active with Accept=no, root:teddy-library-discovery-writer, SocketMode0660, DirectoryMode0750, RemoveOnStop=no. Final readback shows same PID/state. No health request/socket I/O/DB open was made, so previous READY remains historical. No operating service/socket/systemd/Docker/data/model change.

### Explicit decision gate and next action

No existing variant provides both the canonical direct-mode automatic stale recovery contract and verified adversarial active-path/identity-collision protection. Taking B-option alone leaves the unsafe helper; taking the operating release changes canonical direct support; taking the other race fix fails direct stale recovery. The user explicitly requires stopping if direct cleanup removal/support change or a new direct-vs-activation policy is needed. Therefore no Writer candidate was selected or modified, no new product tree/edit/test/build/promotion proceeded; tests/builds executed this attempt=0 and new image ID=NONE. This is a design-compatibility stop, not a new safety-test failure. Existing successful activation operation is not reclassified as failed.

Required decision: whether to retire canonical application-managed direct-mode automatic stale cleanup and align supported service startup with the CURRENT operating --systemd-socket lifecycle. If approved, preserve inherited FD ownership/close semantics and protocol and validate restart/recovery via the systemd-owned socket lifecycle, retaining historical direct FAIL and collision negative controls. No operating service change is proposed or performed. If direct automatic recovery must remain supported, existing candidates do not supply a validated solution; do not invent a design here.

New evidence: /opt/missav-dlp-web/source-evidence/dldws001-writer-lifecycle-20261028-ev8n9trv, root-owned0700, with sources/, pairwise diffs, runtime metadata and RESULT.json/RESULT.md. RESULT.md SHA-256 650e196e3dc44b836d25d4f063484e75bd35bcfdd7936b7e65b8109a94c912ed; evidence-sha256.json SHA-256 1aab4dca60ab6da14b27fd1073dbdfd4c0b116185a9c23ba5d5746ae9effa4d9. Only paired ACTIVE_WORK/handoff result documents changed. DLDWS-001 remains IN_PROGRESS with the same paired requirement and 1.0.0 contracts; all other routes, stage code/models/services, prior history and backup policy unchanged. Any later promotion still requires all Writer/Python3.10/final-overlay/Downloader/stage-boundary gates; operating deployment requires separate explicit approval and maintenance/replay/rollback checks.

## CURRENT USER APPROVAL — DLDWS-001 WRITER LIFECYCLE RESTORATION / PHASE 2 (2026-10-28)

### OBJECTIVE

Minimally restore canonical Writer socket-lifetime safety using existing verified candidates, preserving existing architecture/support modes, then resume Downloader canonicalization phase2 only if every gate passes. DLDWS-001 remains IN_PROGRESS with downloader,discovery-writer-safety, contracts 1.0.0. Registration base 38cfeacaabbbfd2981635de4404509be35aebe37. No task/router/contract/other-workstream changes.

### APPROVED_SCOPE

- Register this identical approval in both ACTIVE_WORK files and canonical handoff, validate governance/scope/diff and normal-fast-forward/readback BEFORE product work. Reverify protected phase2 and Writer review evidence, previous Downloader manifest e683cba4b2e8a87ddd009901cb93773a563259596a7ef2bf925cc93798a772de; preserve all originals. Use a fresh isolated product/evidence location.
- Compare canonical Writer SHA 8898087c4830a6e2729c5593377224a9cfa518147aa0ec40bdc554cba392410e, B-option commit b0831048b3788b9a86a180f040b0152145a079c7, immutable operational release sha256-709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d, failed direct race-fix candidate and current/stronger smokes. Trace hashes/provenance/direct cleanup/socket FD transfer separately; read-only recheck current Writer executable/config and service state without exposing secrets or touching sockets/DB.
- Prefer reusing the existing approved and operationally verified socket-activation lifecycle. After comparison, choose only clearly compatible minimal Writer lifecycle/source/smoke files in a new isolated tree. Preserve operating activation path and systemd-owned socket, client protocol/path/type/UID/GID/mode, DB/provenance/replay, direct-mode active protection if retained and stale/restart recovery. Do not wholesale transplant a candidate or assume distinct variants equivalent.
- Reuse bounded strengthened synthetic tests, retaining the reproduced active-path deletion/identity-collision case and trustworthy negative/positive controls: real listener/path survival, stale-only cleanup, old listener termination/new bind-health, metadata, parent/path replacement, symlink/regular-file safety, protocol, DB/provenance/replay and activation FD contract. Never treat a different inode as proof. No Downloader image build before Writer safety and stale/restart recovery PASS.
- Only after source provenance, Writer safety/recovery, Downloader manifest/overlay, scope and operating/data invariance PASS: resume the previously approved Python 3.10 isolated image build ONCE, unchanged 21 ordered source patches and final overlay. Record actual build inputs and unique test image identity. Verify final module/template/library hashes/import, 4-download/1-global-MP4 policy, admission/storage/restart/journal/input preservation, mock NAS SHA/no-clobber and Stage9/11/12 interfaces. No actual downloads, conversion, NAS/stage/model work. Any build or required test failure stops without unapproved repair/repeated builds.
- ONLY if ALL Writer/build/final-image/Downloader/stage-boundary/scope/governance/fast-forward gates PASS: normally commit/push minimal verified Writer lifecycle/smoke, approved Downloader overlay/hash manifest, minimal Dockerfile integration and three result documents from isolated tree; remote HEAD/file-hash readback required. Otherwise promote no product code and document actual results/decision only.

### STOP CONDITIONS / PROHIBITED_SCOPE

If integration requires a NEW activation-vs-direct policy choice, removal/change of direct support, changed operating Writer behavior, service/systemd change, or cannot satisfy both active protection and stale recovery, stop without candidate promotion and report the decision. A clearly compatible minimal correction within existing approved architecture may proceed; do not invent a new architecture or treat the stale-recovery-failing candidate as complete.

No operating Docker stop/restart/deploy/tag overwrite/Compose change, Writer service/socket/systemd mutation, operating DB/NAS/Jellyfin/tasks/queue/settings/media/subtitle/NFO/poster write, real download/retry/remux/model/subtitle execution, Stage9/11/12 source/model/service/timer/contract change, old release/evidence/candidate/dirty-tree overwrite, secret disclosure, test skip/bypass/weakened assertions, failed-to-PASS relabeling, broad refactor/new task/contract/router change. Preserve DLDWS history, backup policies and concurrency 4/1.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Report candidate lineage, design compatibility, actual Writer safety/stale/smoke, Python3.10 build, final source/regression/stage boundary and conditional promotion independently; old PASS is historical, not a current run. Evidence must include selected variants/files, actual active-listener and stale/restart proof, image identity and final hashes/tests, exact GitHub scope and readback. PRODUCTION_CHANGED=NO, DEPLOY=NOT_RUN. If any policy/design or mandatory gate remains unresolved, stop and document exact next user decision; operating deployment always needs separate approval and fresh maintenance/replay/rollback gates.

## DLDWS-001 WRITER SMOKE RESUME RESULT — IMPLEMENTATION DEFECT / STOPPED (2026-10-28 KST)

WRITER_SMOKE_ROOT_CAUSE=INCONCLUSIVE; WRITER_SMOKE_FIX=BLOCKED; WRITER_SAFETY_ASSERTIONS=FAIL (retained failure of byte-identical canonical source, no new test execution); PYTHON310_BUILD=NOT_RUN; FINAL_IMAGE_SOURCE_MATCH=NOT_RUN; DOWNLOADER_REGRESSION=INCOMPLETE; STAGE9_11_12_BOUNDARY=INCOMPLETE; CANONICAL_PRODUCT_PROMOTION=BLOCKED; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

### Evidence and stop condition

- Current approval was normally fast-forwarded and exactly read back at 3802122f9f269d41a4cb6d2826de6aec79ef48f1 before product work. Preflight canonical base f2ebcb1f970989a6a5f998fea301bc811a16c64b matched remote; routes/contracts/IDs unchanged. Reverified prior permanent manifest e683cba4b2e8a87ddd009901cb93773a563259596a7ef2bf925cc93798a772de and all 2399 preserved files, original smoke, phase1 candidate/diff/provenance/plan and prior phase2 failure record; existing evidence untouched.
- Read-only review found current canonical teddy_library_discovery_writer.py SHA-256 8898087c4830a6e2729c5593377224a9cfa518147aa0ec40bdc554cba392410e EXACTLY matches the implementation with a previously reproduced active-listener unlink. It probes stale status once, then relies on the socket identity tuple before dir_fd unlink (_prepare_socket_parent). This is not the protected race-fix/socket-activation candidate and is not a finding about the running production Writer.
- Reverified historical failure summary SHA-256 6ce9c4d503231c5fef864077da0b6cb83260a6ad76bb0d69d663fceb963b77f2, Python 3.10.22 full log b8e69a40ca8e3e1407e7093cda88d68605b3e9a50368ba23ebc13592329686df, and collision controls 8becbb282dd6845b20ddbbb9fc0b3e23a0dc3a69c27fde244759f0697d662a84. The log shows actual replacement bind/listen/health with real unlink: ('active replacement socket path was unlinked', {'identity_collision': True, 'cleanup_unlinks': 1}). Only the identity key was aliased to model collision; this is an actual synthetic unsafe unlink, not evidence of physical inode reuse in the prior Docker build. Historical 32 tmpfs allocator trials observed zero equal identities. Physical reuse/root diagnosis of the previous build remains INCONCLUSIVE.
- Historical stronger smoke already passed protocol, DB/provenance replay, restart/stale recovery and other boundaries before failing the mandatory colliding-identity case. The separately preserved race-fix candidate passed active protection but failed stale recovery and was not promoted. Separate socket-activation evidence must not be attributed to this canonical direct-cleanup source. No previously successful protected candidate is declared failed; it simply is not the byte-identical canonical implementation under review.
- The user's explicit condition says to stop on an actual Writer implementation defect or inability to fix within one test file, and forbids Writer product edits. That condition is met before smoke modification. No unsupported inequality was removed and no assertion weakened/skipped. Smoke before=after SHA-256 898340437a06fb589d1309bfa07dbd059cd5da41502e07a975d81e5d8f7fb4f9; actual diff empty. New test executions 0, new builds 0, new image ID NONE; no new Python run. Final-overlay hash/regression/stage gates remain unexecuted, not PASS.
- New isolated tree /tmp/dldws001-writer-resume-20261028-9pcil93b remains clean. New root-owned evidence /opt/missav-dlp-web/source-evidence/dldws001-writer-resume-20261028-uscdwvz5 preserves source/hash comparison, copies of historical proofs and RESULT.json/RESULT.md. RESULT.md SHA-256 a794ec1e7dc59ac5ba78757b00a8f486a934e4d6aab3a29189bf812b8d9f82f2; new-evidence-sha256.json SHA-256 4a19a4f945966da15d232262b1db5d0fd8a0e62cac8bdc2ecc8cf5513fb99d26. Old source/candidate/evidence paths unchanged. No Docker, production socket/service/data/model/stage operation performed in this attempt.

### Next decision

Only these two ACTIVE_WORK documents and canonical handoff are updated. No smoke or product promotion. Separately authorize addressing canonical Writer lifecycle safety or bounded integration/compatibility of an existing verified lifecycle candidate, preserving active-listener and stale-recovery guarantees. Do not choose a design, transplant the protected candidate, skip collision coverage or retry build under the current smoke-only authority. Any future source promotion requires all phase2 gates; any operating deployment additionally requires explicit authorization and maintenance/replay/rollback verification. DLDWS-001 remains IN_PROGRESS with downloader,discovery-writer-safety; all other routes/contracts, original history and backup policies remain intact.

## CURRENT USER APPROVAL — DLDWS-001 WRITER SMOKE / PHASE 2 RESUME (2026-10-28)

### OBJECTIVE

Minimally correct the existing Writer smoke's unsupported socket identity assumption, retain safety assertions, and resume the approved isolated Python 3.10 final-overlay validation and conditional source promotion. DLDWS-001 stays IN_PROGRESS, downloader,discovery-writer-safety, contracts 1.0.0; no contract/router/other-workstream changes. Registration base f2ebcb1f970989a6a5f998fea301bc811a16c64b.

### APPROVED_SCOPE

- Register this identical approval in both ACTIVE_WORK files and canonical handoff, validate governance/scope/diff and normal fast-forward/readback before product work. Read-only verify previous permanent phase2 evidence and manifest e683cba4b2e8a87ddd009901cb93773a563259596a7ef2bf925cc93798a772de, original failing smoke, source candidate hashes/provenance/plan and build failure log. Preserve all old evidence; use a fresh isolated product tree and separate new evidence location.
- Inspect shutdown/listener lifetime, stale classification/removal, path absence, new bind/type/permission/ownership/health, and unchanged DB/provenance replay. If the identity inequality assumption is confirmed wrong, modify ONLY teddy_library_discovery_writer_smoke.py minimally: replace that unsupported assertion with observed listener termination, safe stale removal, new socket metadata and health/DB/replay guarantees, reusing existing tests. Retain all active/stale/path/parent identity, symlink/regular-file/ownership/race/protocol/fail-closed protections. Root cause of the original inode reuse remains unconfirmed unless actual evidence establishes it. A Writer implementation defect or inability to fix safely within one test file stops work without product changes.
- Run the corrected smoke ONCE under Python 3.10 in isolation before the full build. Record exact diff, pre/post hashes, test count/outcomes and retained assertions. If smoke fails, no image build. After PASS, reverify and reuse unchanged approved Downloader overlay/Dockerfile, old patch order and final-overlay position. Record actual base/uv/SpoofDPI/package inputs; use unique tags, no production mounts/network. Perform ONE new full image build; any new failure stops without unrelated repair/rebuild. Do not claim cached safety checks as newly executed; ensure affected important checks execute.
- If build PASS, run existing bounded synthetic final-image checks: all 9 module/template hashes and library 500, Python 3.10 parse/import, admission/atomic persistence and save failures, terminal-job replay hold and interrupted recovery, download 4/MP4 global 1, HLS/legacy-TS/MP4 journal linkage, input/fragment preservation, NAS mock SHA/no-clobber/completion and publish-failure source preservation. Check canonical Stage9/11/12 source invariance, runner separation, Writer interface, task/local-result/hash/sidecar fields, subtitle failure independence and publication provenance/no-overwrite. No real stage/model/subtitle operations or product-quality claim.
- ONLY if all smoke/safety/build/final-source/regression/boundary/scope/governance/fast-forward gates PASS: promote the verified Downloader overlay/hash manifest, minimal Dockerfile integration, ONLY this Writer smoke fix and the three result documents from a fresh isolated product tree. No other stage or Writer implementation source. Read back remote HEAD and changed-file hashes. If any required gate FAIL/UNKNOWN, product promotion remains BLOCKED; commit only actual result documentation.

### PROHIBITED_SCOPE

No operating Docker stop/restart/deploy/Compose change, operating image/tag change, Writer product/socket/systemd change, real download/retry/remux/NAS transfer, operating state/queue/DB/settings/media/NFO/poster/subtitle mutation, Stage9/11/12 code/model/service/timer/contract change, old candidate/evidence/dirty-tree alteration, secrets in Git, test skip/bypass/false PASS or safety weakening, broad refactor/new task/contract/router change. Preserve concurrency policy 4/1, DLDWS history and remaining backup policies.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Report original root cause as CONFIRMED or INCONCLUSIVE separately from fix/safety PASS. Record smoke diff/hashes and actual checks, one build outcome, final-image tests/identity and stage boundary limits, source lineage, preserved evidence and normal remote readback. All required gates must pass for conditional product promotion; otherwise stop and document exact cause and next decision only. Earlier failed attempt stays historical, not erased. Any later operating deployment requires separate approval with fresh maintenance/replay/rollback safety. PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN throughout this phase.

## DLDWS-001 PHASE 2 RESULT — BUILD FAILED / PROMOTION BLOCKED (2026-10-28 KST)

PHASE2_AUTHORIZATION=PASS; CANDIDATE_SHA=PASS; CANDIDATE_PRESERVED=YES; PYTHON310_BUILD=FAIL; FINAL_IMAGE_SOURCE_MATCH=NOT_RUN; DOWNLOADER_REGRESSION=INCOMPLETE; STAGE9_11_12_BOUNDARY=INCOMPLETE; CANONICAL_PRODUCT_PROMOTION=BLOCKED; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

### Actual evidence

- Authorization commit 74c3dec14bb5e068eade0b0a1916611b61eac4ed was normal-fast-forwarded and exactly read back before product work. Phase-1 plan SHA ba51464108857bef82cac65785371b7136ed98cc04de74f92fa7970091e41e9e, all 12 listed file hashes, retained provenance, exact canonical-to-candidate diff and current live image/10 overlay file hashes were reverified. Original candidate/evidence and dirty worktrees unchanged.
- Permanent root-owned 0700 preservation: /opt/missav-dlp-web/source-evidence/dldws001-phase2-20261028-lpdjm9u6/phase1. All 2399 source/evidence files were SHA-verified against original. Parent preserved-sha256.json SHA-256 e683cba4b2e8a87ddd009901cb93773a563259596a7ef2bf925cc93798a772de; no operating state/settings/DB/media/secrets copied. PHASE2_RESULT.md SHA-256 952e1254c35d73c59433e32e5d902d17731640c7dbda6866aa9e8503318d0bb6. Candidate hashes remain phase1/evidence/candidate-files.sha256, not final-image hashes.
- New isolated product tree /tmp/dldws001-phase2-product-20261028-c1szqs49 contains only unchanged approved overlay/Dockerfile deltas against authorization HEAD; no product commit/push. Dockerfile SHA 006f008ec5b12d572d39755a505d0ca43b675012819ef7b4c68860a8b52cb2a9 and existing source-patch order unchanged. Exactly one isolated docker build attempted with unique unused tag dldws001-phase2-validation:20261028-lpdjm9u6; no final image ID/tag produced. Build exit 1 after 42.32 seconds; no retry/repair/bypass performed.
- Exact failure: Dockerfile:59, stage-0 22/78, teddy_library_discovery_writer_smoke.py:243, assert socket_identity(sock_path) != socket_identity_before. Existing synthetic Writer restart smoke expects a newly created socket's device/inode/type/uid/gid tuple to differ after stale-path removal. Assertion failed. Inode reuse is a possible explanation, not a proved production Writer defect. The contract warns against relying on inode inequality alone as replacement proof. No Writer product/test code was changed.
- Eleven preceding build smoke RUN commands (steps 11–21), dependency imports and pre-patch source compilation passed. The failure occurs BEFORE all 21 source patches and final overlay. Final-overlay tests run: 0; final-image hashes/import, Downloader regression and Stage9/11/12 boundary gates are NOT_RUN/INCOMPLETE, never inferred from phase-1 or pre-overlay PASS. Canonical stage/writer input source manifest is preserved, but final-image invariance, static/interface/sidecar/provenance/no-overwrite verification remain uncompleted. No ASR/speaker/translation-quality PASS is claimed.
- Observed Python build environment 3.10.22. Resolved Python index sha256:6ff506466f8b1e981719b468cc0023b8ef000b983cdec0eafe119d01f379e31d, amd64 manifest sha256:7b6bd969dda3ecfca0655524e338b57a8b8cd692a9362e3d55b5a3ef49b07256. uv index sha256:af22a52f5eafef3d78e551599d405c02df61919d18028f0cea8eda93bc9986d0, amd64 manifest sha256:8b7774a14bb3abde914fda03efcb83f1f7e9163124e5c13e7fb4cc825293f5fa; uv version not independently queried. SpoofDPI main preflight commit 0b49eafe80fca3636fdf58a338b405f663c9c37d, installer SHA d2f556de520c32f9bf266d96a13620b196f9887da4db46b681bc87af9c4cc48c; build installed v1.5.5. Installer snapshot was separate, not hash-attested inside failed layer.
- Build installed blinker 1.9.0, certifi 2026.10.23, cffi 2.1.1, click 8.5.0, curl-cffi 0.17.0, flask 3.1.3, itsdangerous 2.2.0, jinja2 3.1.6, markupsafe 3.0.4, pycparser 3.11, typing-extensions 4.16.0, werkzeug 3.1.9, yt-dlp 2026.10.21. Existing requirements unchanged; resolved versions are observations, not a new approved dependency policy. Base/uv/main/latest-release, apt repositories and lower-bound package inputs remain variable; full-image reproducibility is unverified. Full build log and resolved-input/phase2-result JSON are in permanent parent evidence/.
- Post-failure read-only verification: operating missav-dlp-web image sha256:dd5d4e96f0292ff931edd8a239387d8de735243d13d942032ac8c8afacce2c77, PID, StartedAt, running/restarting state and all 10 selected source hashes unchanged. No production container/tag/Compose, mounted state, network, Writer socket, Stage9/11/12 release/model/timer/service or operating data changed. No image cache cleanup.

### Next decision

Product promotion is forbidden while the build gate fails. Separately approve narrow review/correction of the existing Writer smoke's socket-identity assumption while preserving lifetime/ownership safety, followed by another bounded phase-2 build; do not skip/weaken the failing test or infer a need to change production Writer behavior. No further product work or retry in this attempt. Only these two ACTIVE_WORK documents and canonical handoff are updated. DLDWS-001 / IN_PROGRESS, paired requirement, all routes/contracts, historical approvals/evidence and remaining backup policies unchanged. Operating deployment still requires separate explicit approval with fresh maintenance/replay/rollback checks after all source/image gates pass.

## CURRENT USER APPROVAL — DLDWS-001 PHASE 2 (2026-10-28)

### OBJECTIVE

Validate the preserved phase-1 source in an isolated Python 3.10 Docker image and conditionally promote only the verified Downloader overlay and minimal build integration. DLDWS-001 remains IN_PROGRESS with downloader,discovery-writer-safety under both 1.0.0 contracts. Writer participation remains shared tracking and invariant/boundary verification; other workstreams and routing are unchanged.

### APPROVED_SCOPE

- Register this identical phase-2 approval in both ACTIVE_WORK files and canonical handoff, validate governance, normal-fast-forward and exact remote readback BEFORE isolated product work. Registration base e046d86a8a8df9cc51f1d47ac264fed9f05e656e.
- Reverify phase-1 candidate /tmp/dldws001-source-candidate-20261028-0e99u5sg/candidate, its manifest, exact diff, provenance and INTEGRATION_PLAN.md SHA-256 ba51464108857bef82cac65785371b7136ed98cc04de74f92fa7970091e41e9e. Preserve candidate/source evidence in a new collision-free root-owned permanent location; copy no secrets/operating data. Missing or changed candidate stops work; never substitute obsolete 20261022 queue/safety for the approved 20261027/live lineage.
- In a new isolated product tree, retain existing 21 ordered source patches and static/PWA/final verification, then apply the verified final overlay exactly once. Read-only identify current image/source, actual Python 3.10 base digest/version, uv:latest, SpoofDPI main/install artifact and package inputs/versions, storage and unique test image/container names. Build only a unique isolated test image; record resolved inputs without silently upgrading/replacing them. Build failure stops product work.
- Against FINAL overlay image, check 9 Python/template hashes and unchanged library 500, Stage9/11/12 source invariance, Python 3.10 syntax/import and overlay order. Reuse small existing offline synthetic tests for admission/persistence errors/state-file protection, terminal replay holds and interrupted recovery, download cap 4/global MP4 cap 1, journal/state linkage, HLS/legacy-TS/source/fragment preservation and NAS no-clobber/hash-size-completion/failure preservation. No actual downloads/remux/NAS calls.
- Verify static/minimal side-effect-free Stage9 generic/dedicated runner separation, Writer socket interface, task/local-result/hash/publication and Stage11 sidecar/input/failure-isolation fields, Stage12 provenance/no-overwrite, without changing stage behavior. Stage11 release/models/timers remain unchanged; no ASR/speaker/translation-quality PASS is implied.
- ONLY if EVERY required gate PASS, including no unexpected interface changes, exact scope, governance/diff checks and latest-remote fast-forward: commit/push verified Downloader overlay sources/hash manifest and minimal Dockerfile integration from an isolated product tree; normal remote readback must verify files/hashes. Preserve root pre-patch sources and existing patch order. If any gate FAIL/UNKNOWN, do not promote product code; document cause and next decision only. Record actual results in these same three documents.

### PROHIBITED_SCOPE

No operating container stop/restart/replacement/deployment or Compose up/edit, operating image/tag overwrite, production network/volume attachment, actual download/retry/MP4 conversion/NAS publication, task/journal/settings/DB/NAS/Jellyfin/media/subtitle/NFO/poster write or deletion, Stage9/11/12 product/service/timer/model/contract change, Writer socket/systemd change, old candidate/evidence or protected dirty-tree mutation, concurrency-policy change, weakened/masked checks, build-system/package refactor, routing/contract change or new task ID. Do not run the operational CMD in test containers; use isolated synthetic paths and no production mounts/network.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Report authorization, candidate integrity/permanent preservation, target Python 3.10 build/final source match, representative Downloader regressions and stage boundaries independently. Preserve resolved build inputs, final file hashes, test counts and exact scope. Conditional product promotion is authorized in THIS phase only after all gates PASS; deployment remains NOT_RUN and PRODUCTION_CHANGED=NO. On build failure or unexpected interface/gate failure stop product work, retain evidence and document precise blockers without speculative repair. After successful promotion, any operating deployment requires separate explicit approval with fresh maintenance/replay/rollback gates. Historical phase-1 prohibition on promotion/build is superseded only by this bounded phase-2 approval; all historical evidence and original DLDWS/backup obligations remain.

## DLDWS-001 LIVE-SOURCE PHASE 1 RESULT — 2026-10-28 KST

CANONICAL_SOURCE_PREFLIGHT=PASS; LIVE_SOURCE_MATCH=PASS; OVERLAY_PROVENANCE=PASS; SOURCE_CANDIDATE=PASS (isolated scoped source/representative offline validation only); OFFLINE_VALIDATION=PASS; PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN.

### Evidence and candidate

- Approval registration d1a16774745437eef1952d58c7982cb02d964906 was normally pushed and remotely read back before source work; previous canonical base 5d1eadacc71b25a8066f1483757008f7dfdb8253. Actual CT108 read-only image/source recheck matches sha256:dd5d4e96f0292ff931edd8a239387d8de735243d13d942032ac8c8afacce2c77 and all five user-provided source hashes. These are direct checks in this phase, unlike earlier user-submitted evidence.
- New root-only isolated artifact: /tmp/dldws001-source-candidate-20261028-0e99u5sg. candidate/ contains canonical source plus Dockerfile final overlay/hash/compile layer and downloader_runtime_overlay/ (9 Python sources and 1 Downloader template); canonical-raw/, baseline/, live/, runtime-render/, evidence/ and INTEGRATION_PLAN.md distinguish raw canonical, offline patch-render, selected live source and test output. No credentials/environment/settings/DB/tasks/queue/media copied. Existing dirty worktree and all old candidates/evidence untouched. No candidate product code committed or pushed.
- All 21 ordered source patch steps succeeded in isolated replay; static asset/PWA rendering was additionally reproduced. Even after these, canonical lacks queue/safety entirely and loses live task persistence/replay safeguards, download-vs-MP4 worker separation, HLS/legacy-TS recovery, source/fragment preservation and SHA/no-clobber publication. App/bootstrap/entrypoint/generic/storage/admin must be integrated together; routing has only a fail-closed error-message difference. The template's remaining difference is existing Downloader summary/retry CSS/placement, with no Stage9/11/12 markup delta. The library module, SpoofDPI and reliability JS already match; library 500 is retained without overlay. Twelve used dependency files hash-match canonical patch output.
- Every overlay file matches live and a separately retained source, recorded in evidence/provenance.json. Crucially queue/safety/entrypoint match /opt/missav-dlp-web/backups/dldws001-legacy-ts-20261027-r09PUC/image-context, not the older 20261022 queue/safety. App/bootstrap/generic/routing/admin match retained startup-safety sources; storage matches the NAS no-clobber source; template matches ui-alignment. Image COPY history corroborates source overlay ordering. Selected source lineage is PASS; full original dependency/base-image reconstruction is not claimed.
- evidence/canonical-to-candidate.diff and per-file post-patch diffs give exact changes; evidence/candidate-files.sha256 and hashes below identify the reviewed candidate. INTEGRATION_PLAN.md SHA-256: ba51464108857bef82cac65785371b7136ed98cc04de74f92fa7970091e41e9e. Temporary artifacts must be hash-reverified before later promotion; their local path is not a permanent Git source archive.

### Validation and limits

Python 3.10 grammar plus host compile PASS for 9 modules and unchanged library. Existing startup-recovery suite 23/23 PASS; SSH no-clobber synthetic suite 14/14 PASS; existing process-shared MP4 lock test PASS (maximum 1 across 3 children); download cap 4 assertion PASS; existing library API fixtures PASS (252 HTTP 200, 501 HTTP 503); library UI and file-management navigation smoke PASS. No normal app import, live workers, media conversion or remote publication. Execution used host Python 3.13 with existing fixture dependencies; production Python 3.10 image build/import validation was not performed. Historical target-version and operational evidence remain historical. The first startup attempt had 22 passes/one missing negative-control fixture; copying that old before-file into the separate test fixture fixed the test setup, with no product change. Original log and passing rerun retained. No all-safety, whole-image reproducibility, deployment or subtitle-quality PASS is inferred.

### Integration plan and next decision

Review/explicitly approve bounded product promotion separately. Keep canonical raw sources and their existing anchor-sensitive Dockerfile patch order; apply verified Downloader overlay only after final source/static/PWA patches and existing final verifier, then verify hashes/compile. Never place already-patched live app/entrypoint before those patch scripts. Existing pre-overlay build smokes are insufficient: a separately authorized isolated build must check FINAL overlay output on target Python 3.10 with synthetic startup/import, retry/persistence/MP4/NAS mock and UI/boundary validation. Record/pin resolved Python base, latest uv/main SpoofDPI and package inputs before claiming image reproducibility; no dependency redesign or build was performed here.

Shared app/task lock/schema, local_result_paths/sha256, publish-pending/completion and subtitle sidecars are interfaces to preserve for Stage11. No Stage9/Writer/Stage11/Stage12 source, contract, routing or runtime changed. The full older running image's unexamined transitive stages must not be copied wholesale; newer canonical stage revisions require separate boundary validation before any full rebuild. SIGTERM behavior is not repaired by this candidate; preserve the approved SIGINT shutdown path and separately authorized maintenance/replay/rollback gates for any future deployment.

Both DLDWS-001 routes remain IN_PROGRESS, requiring downloader,discovery-writer-safety under 1.0.0. Governance/Stage9/Stage11 routes, original purpose/approvals/operating and recovery history, completed library fix and remaining backup policies are unchanged. Next decision: user review of this isolated candidate and explicit product-promotion scope; no automatic promotion/build/deploy or further implementation in this phase.

### Candidate hashes (relative to overlay unless noted)

```text
f2ffdc1542f1203e7c533bf0116d617bb9f7d2a9d9fb937455b75f17d640244e  app.py
b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3  teddy_bootstrap.py
52e1801aa35745891ea8c6946efde20c9752598bdfeedf20c5f13a7581966d03  teddy_download_safety.py
73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31  teddy_downloader_admin.py
c36799eace49e3f6df7fbdce69524c6f9f5d31a8b4588d1d65f14993b44c1357  teddy_entrypoint.py
f19362ebeecf6d517c7acbe97629c2c34f97017957c0a324d090fc45b6abf339  teddy_generic.py
bd2f29b1df32cef4e60d2eb2b93637157d0f3e0fd38a706f4ef0312a835a3d53  teddy_mp4_queue.py
275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231  teddy_routing.py
d678abce28a0545d7e9d47633f79cff729c18d7e9436b82c2c31c2921fe914f9  teddy_storage.py
4d379e37c76e25781ea4eda8d169af5f24d70a4d53ef74808dc088c37b85766f  templates/index.html
006f008ec5b12d572d39755a505d0ca43b675012819ef7b4c68860a8b52cb2a9  Dockerfile
fd615dafaa3ae91f39daa4653d7f8ebe55a154be032191bcb4390a75451708ee  teddy_library_api.py (unchanged canonical)
```

## CURRENT USER APPROVAL — DLDWS-001 LIVE-SOURCE CANONICALIZATION PHASE 1 (2026-10-28)

### OBJECTIVE

Prepare and validate a minimal isolated Downloader source candidate that preserves the currently working runtime and establishes how to reproduce it from canonical source. This is not product promotion or production deployment. DLDWS-001 remains IN_PROGRESS with downloader,discovery-writer-safety and contract versions 1.0.0; Writer participation is shared tracking and Writer-invariance only.

### APPROVED_SCOPE

- Register this identical approval in both selected ACTIVE_WORK documents and canonical handoff; validate and normal-fast-forward/read back before candidate source work.
- Recheck the actual CT108 image and source hashes read-only. Copy only identified, verified Downloader source files into a fresh isolated analysis/candidate location; no environment, credentials, settings, DB or download data. Compare app.py, teddy_storage.py, teddy_mp4_queue.py, teddy_download_safety.py, teddy_routing.py, teddy_bootstrap.py, teddy_entrypoint.py, Dockerfile and relevant build patches. Confirm existing teddy_library_api.py MAX_TITLES=500 is retained.
- Trace runtime/build-patch/overlay order, dependencies, ownership and verified features; include provenance-verified missing MP4 modules and only required Downloader deltas in a candidate. Produce exact diff, hashes and minimum reproducible integration/build plan. Reuse historical successful evidence where applicable; run syntax checks and small representative existing offline regression tests with isolated fixtures. Do not substitute old queue/safety candidates for the current live versions.
- Record results in both DLDWS-001 ACTIVE_WORK documents and canonical handoff. Only documentation may be committed/pushed; candidate product promotion needs separate review/approval.

### PROHIBITED_SCOPE

No live Docker build/restart/replacement/deployment, operating Compose edit, actual download/retry/remux/NAS publication, task/queue/DB/settings/media change or deletion, secret capture or Git disclosure, Writer socket/systemd change, Stage9/Stage11/Stage12 source/model/service/timer change, protected dirty-worktree or old-candidate/evidence overwrite/reset, new broad refactor, contract/design change, or unapproved canonical product promotion. Preserve original DLDWS history and remaining backup policies.

### ACCEPTANCE_CRITERIA

Canonical preflight and authorization readback PASS before source work; fresh live image/source identity and provenance assessed explicitly; minimal candidate retains download max 4, global MP4 max 1, failed-job hold, atomic task persistence, recoverable media/fragment preservation, NAS no-clobber, verified completion-before-cleanup, task/lock/ownership boundaries and library 500. Exact changed-file hashes/diff and rebuild plan with evidence gaps; small existing offline checks reported accurately. Existing Stage9/Writer/Jellyfin and Stage11/Stage12 boundaries unchanged. BUILD=NOT_RUN, DEPLOY=NOT_RUN, PRODUCTION_CHANGED=NO. A live source hash match is not by itself all-safety or rebuild PASS.

### EVIDENCE AND NEXT_DECISION

User approval received 2026-10-28. Registration base and freshly checked remote SHA 5d1eadacc71b25a8066f1483757008f7dfdb8253. Expected user-provided image sha256:dd5d4e96f0292ff931edd8a239387d8de735243d13d942032ac8c8afacce2c77 and source hashes are to be rechecked; previous audit identified runtime overlays and absent canonical MP4 modules, not an authorization to recreate existing features. Stop if identity/access/scope cannot be verified without bypass. The phase ends with a validated isolated source candidate, provenance and integration plan. Separately approve any canonical product promotion and subsequent build/deployment; do not automatically proceed. Existing task IDs, routes, contracts and other workstreams are unchanged.


## DLDWS-001 BACKUP CLEANUP RESULT — USER-SUBMITTED (2026-10-28 KST)

The user reports executing the previously approved limited preservation and cleanup operation. All operational observations and results in this entry are user-submitted; Codex did not rerun server commands, independently verify the results, copy files, or delete data during this documentation phase.

- PVE host `pve`; Data_5TB reported as `/dev/sda1`, ext4; CT108 running. The user reports preserving 10 configuration/state files under `/var/backups/missav-dlp-web/20261020/`, with individual SHA-256, size, and permission checks PASS and `PRESERVED_MANIFEST=PASS`.
- The user reports a new CT108 PBS snapshot `backup/ct/108/2026-10-28T01:44:23Z`. Restore verification of the contents inside the PBS snapshot was NOT_RUN; snapshot existence is not a restore test.
- The user reports `ALL_DELETE_PRECHECKS=PASS` and personally entered `DELETE_TWO`, then deleted exactly `/mnt/pve/Data_5TB/dldws001-backups/backup-20261020-110732-TbdQOd` and `/mnt/pve/Data_5TB/dldws001-backups/root-ts-legacy-four-20261027-v1`; subsequent path-absence checks were reported as `DELETE_TWO_BACKUPS=PASS`. Those directories are reported absent after cleanup, not currently preserved. Historical archive/restore evidence below remains preserved as historical evidence, and other backup-preservation obligations remain unchanged.
- User-reported pre-delete directory sizes: 32G and 6.7G; filesystem free space approximately 2.8T before and 2.9T after. Actual reclaimed byte count was NOT_MEASURED; do not infer it from rounded measurements.
- The scoped two-directory operation is recorded as complete based on user-submitted evidence; no additional deletion, copy, operational command, source or service change is authorized by this result. DLDWS-001 remains IN_PROGRESS, shared by downloader and discovery-writer-safety; all routes are unchanged. Preserve existing approval, recovery and deployment records. Any future work follows the applicable existing task approvals.


## HISTORICAL USER-APPROVED LIMITED BACKUP PRESERVATION RELEASE — 2026-10-28 KST

### OBJECTIVE AND APPROVAL

Under existing shared DLDWS-001 / IN_PROGRESS, the user explicitly authorizes a narrowly conditional release of prior backup-preservation obligations for exactly these two Proxmox Data_5TB directories, after the ten specified configuration backup files have been safely copied and SHA-256 verified on CT108:

1. /mnt/pve/Data_5TB/dldws001-backups/backup-20261020-110732-TbdQOd
2. /mnt/pve/Data_5TB/dldws001-backups/root-ts-legacy-four-20261027-v1

This scoped user decision supersedes prior preservation instructions only for these two directories and only after all gates below pass. It does not erase or rewrite historical backup, deployment, recovery, task or approval evidence; all other backup-preservation obligations remain in force. The existing DLDWS-001 task and its downloader,discovery-writer-safety routing remain unchanged. Writer Safety participation is coordination and preservation of Writer invariance only.

### APPROVED_SCOPE AND ORDER

- This Codex phase registers the approval in these two ACTIVE_WORK documents and the canonical handoff, validates governance and publishes/readbacks the documentation only. FILE_TRANSFER=NOT_RUN; DELETE=NOT_RUN in this phase.
- In the separate subsequent operator phase, after exact canonical approval readback and all fresh gates, preserve the first directory's seven config-snapshot/ files and restore-check/.tasks.json, restore-check/.settings.json and restore-check/.proxy-pool.json: exactly ten files, under CT108 /var/backups/missav-dlp-web/20261020/. Preserve source relative paths and filenames, provenance, sizes and SHA-256 in root-private evidence without committing contents or credentials. Apply root-only access. Never restore these files over operating settings, task records or databases. Stop on existing destination collision or any uncertain identity; do not overwrite.
- Only after all ten destination copies match source count, sizes and SHA-256 and required preserved evidence is confirmed, permit cleanup limited to the two exact directories above: redundant large recovery material and duplicate backup data in the first directory and the second legacy-four backup. No deletion outside these directories. Keep source backup unchanged until copy verification succeeds. User-estimated freed capacity is approximately 38.3 GiB; verify actual selected content and size before deletion rather than assuming that amount.

### REQUIRED SAFETY GATES AND PROHIBITIONS

- Verify actual PVE host identity and Data_5TB mount; the exact paths, directory types, identity and boundaries of both sources; and CT108 identity, target filesystem and whether the destination is covered by a backup. Confirm actual candidate deletion inventory/size, absence of other backup paths or live operational files in the deletion set, and preservation of historical approval/deployment/recovery evidence. Do not follow unexpected symlinks or cross boundaries; if any path, type, file count, source/target identity, conflict, hash or required preservation condition is uncertain or mismatched, STOP before deletion.
- No NAS final MP4/NFO/poster mutation; no live Downloader job, queue, DB or settings overwrite; no Docker/Compose/Writer socket or service, Stage9 timer/runner, Stage11 or unrelated product changes; no backup deletion outside the two exact directories. Never commit credentials, secret keys or configuration contents.

### ACCEPTANCE_CRITERIA, EVIDENCE AND NEXT_DECISION

- Registration must be identical in both shared active-work files; all-workstream structure, DLDWS-001 paired preflight, unchanged independent task preflights and git diff --check pass; normal canonical fast-forward and exact remote readback. Structural registration is not proof of copy or cleanup.
- The first exact directory and data.tar are recorded in existing DLDWS-001 history, including historical source-manifest SHA-256 252491423da01d4f1eeabad3e7caeaeac3e8cb23b2eb46818aba91b7be178d16; historical statements that the archive was preserved remain true as of their original observations, not a claim of current verification or permanent future existence. The second exact path is user-specified; its actual PVE identity and contents remain UNVERIFIED. No PVE path, file count or hash was verified in this registration phase.
- The user separately conducts the PVE/CT108 operator step only after canonical registration readback and fresh verification of every gate. Preserve the original workstream state; this record does not complete DLDWS-001 or authorize any other cleanup. On any failed gate leave original backup data intact and report BLOCKED.


## DLDLIB-001 CLOSEOUT — 2026-10-28 KST

DLDLIB_CLOSEOUT=PASS: user approved closure after the production evidence recorded below: SIGINT shutdown exit 0, existing candidate image deployment, MAX_TITLES=500, authenticated library HTTP 200 and user-confirmed 252 titles displayed in the web UI. The independent API summary/items counts were not read; no broader product-quality completion is implied. The exact deployment and previous blocked-attempt evidence remain below and in canonical history.

ROUTING_RESTORED: Governance INACTIVE / NONE (requires governance); Downloader and Discovery Writer Safety IN_PROGRESS / DLDWS-001 (requires downloader,discovery-writer-safety). Stage9 remains IN_PROGRESS / STG9MEDIA-001 and Stage11 remains IN_PROGRESS / S11-WX011. The original DLDWS-001 purpose, status, approvals, candidates, evidence and backup preservation policy are retained. Earlier DLDLIB-001 scopes, approvals and next decisions below are historical and grant no continuing operation authority. This closeout only edits routing, active-work and handoff documents; it authorizes no code, Docker, NAS/DB/Jellyfin, Stage9, Writer, Stage11 or backup operation.

### ACCEPTANCE_CRITERIA

Restore and structurally validate all routes, pass DLDWS-001 paired and unchanged Stage9/Stage11 preflights and governance smoke, pass git diff --check, normal fast-forward and exact remote readback. Preserve all historical evidence. Original route details are independently anchored at pre-transition commit a7f90446094f6a703d88e5ebb3d3517a8a4ba2f7 and prior document blob IDs below.

### NEXT_DECISION

Governance is inactive; proceed with DLDWS-001 only within its original authorized scope. Any new scope or deployment requires its own authorization. No product/runtime activity is authorized by DLDLIB-001 closeout.


## HISTORICAL CLOSED DLDLIB-001 OPERATIONS — 2026-10-28 KST

The user explicitly authorized the bounded Downloader-only production image deployment below. This supersedes the earlier DLDLIB-001 coding-phase prohibition on image build/container replacement/restart only for this exact operation, conditional on every safety gate. Prior coding evidence, DLDWS-001 and backup policies are preserved. Governance coordinates authorization/evidence, Downloader owns the change, and Writer Safety participates only to verify Writer invariance and compatibility.

### APPROVED_SCOPE

- After this approval is validated, committed, fast-forwarded and read back from canonical, read-only recheck actual CT108 host/container identity, image, complete Compose project/service/image/network/environment/mount/privilege/command configuration (never expose secrets), current file SHA and byte equality with the canonical pre-fix file, old-image/config rollback, live downloads/remux/tasks and MP4 journals, startup replay of old failures/GANA, Discovery DB read-only accessibility, Writer socket and shared-lock compatibility, and independent Stage9 scheduling.
- Only when all gates including startup and rollback safety PASS: build a reproducible uniquely tagged single-file image layer based on the verified running image ID, replacing only /app/teddy_library_api.py with the canonical MAX_TITLES=500 version. No docker commit or full-source rebuild. Verify candidate import/constant and unchanged runtime configuration. Preserve the old image and Compose configuration; replace only the actual Downloader Compose service without dependency recreation and preserve command, networks, mounts, secrets, environment and permissions.
- Verify running container, constant 500, authenticated /api/library HTTP 200 with actual count, list count and default ordering, web File Management library display, and unchanged jobs/queue/journal, Writer and Stage9 status. Any rollback requires a safe startup/replay path and preserved current state; stop if unproven. Record outcomes and precise evidence in ACTIVE_WORK and canonical handoff. User-supplied baseline image sha256:9ceedeba292ae50980e6fb143589b7c0e12d1abf8c34d82fa49de8a5a500402f and file SHA-256 7847786d04ac9af4c533f4163633db837954b5d15f9723b53fe68c50f72ed055 are historical until freshly verified.

### PROHIBITED_SCOPE

No product source change beyond already published constant, unrelated service/container recreation, direct patching of running container, Docker commit, forced job/download/Organizer/Stage9 work, Writer socket/service modification, Stage9 timer/service changes, NAS/Jellyfin/Discovery DB/settings writes, task or queue edits/deletion, backup movement/deletion, Stage11 changes or broad refactoring. No build/deploy if any mandatory safety gate is unknown or fails; no unsafe rollback or startup replay workaround. Do not publish secrets.

### ACCEPTANCE_CRITERIA

Approval readback, all governance checks and clean diff PASS before operations; fresh baseline, restart replay and rollback safety PASS before image creation/deployment. Candidate contains only the approved file difference and reads MAX_TITLES=500; real API and authenticated web UI verification are separate outcomes. If UI is unverified, do not claim full completion. Preserve unrelated services/data. Report each gate independently, image IDs and canonical SHA.

### DLDLIB-001 SIGINT DEPLOYMENT — 2026-10-28 KST

- User requested reuse of candidate sha256:dd5d4e96f0292ff931edd8a239387d8de735243d13d942032ac8c8afacce2c77 and reported SIGINT handled, SIGTERM not handled, prior SIGKILL exactly 30 seconds after SIGTERM, and no PVE kernel OOM log. Those signal/OOM findings are user-supplied. Canonical base was a2a56ae58ab7a756b78643e1460989191cdeaf3d. All three DLDLIB-001 routes stayed IN_PROGRESS; Stage9 and Stage11 routes unchanged.
- User explicitly confirmed a maintenance window with no new download/retry and reconfirmed no running/waiting tasks. Pre-stop: original container ffc4bef1e013c4e784b96bc219f19f6c5491d22937ad138c378dc0c559d7c3b2, old image sha256:9ceedeba292ae50980e6fb143589b7c0e12d1abf8c34d82fa49de8a5a500402f, original library SHA-256 7847786d04ac9af4c533f4163633db837954b5d15f9723b53fe68c50f72ed055; task records 5 complete; JSON queue 0. Backed-up eight Compose files matched original bytes/order; saved environment, old-image identity and candidate override rendered with only image difference.
- docker stop --signal=SIGINT --timeout=30 exited promptly with container exit code 0, OOMKilled=false; no SIGKILL indicated. Post-stop five completed tasks, JSON queue 0 and no legacy .part.ts; tasks SHA-256 27f8d654589a43d9664a132b177fee46f6ac1a88740ef5c8a80c900cb2a447c1 and settings SHA-256 6c11ebcb949b0ad0c65a74af503bb421b2ee41979d72cde53e84c63b0fe115ee matched pre-stop. No large media content was read.
- DEPLOY=PASS: reused existing candidate and changed only Compose service missav-dlp-web with --no-deps --no-build --pull never. New running container f73ccdb2431f916163f99e289288e5c21b3f3572706f85151626bd4902430527 uses the candidate image; python -B import MAX_TITLES=500 and file SHA-256 fd615dafaa3ae91f39daa4653d7f8ebe55a154be032191bcb4390a75451708ee PASS. Post-deployment 25 runtime configuration comparisons passed, including env, image, command, network, ports, mounts, group, user, privileges and restart policy.
- LIBRARY_API=PASS for HTTP: production server logged authenticated user-session GET /api/library?sort=nas_added&order=desc HTTP 200. WEB_UI=PASS from user observation: File Management > held library displayed 252 titles. The separate API summary.total_titles/items counts were not independently read, and no broad product-quality claim follows from the UI observation.
- Post-start task/settings hashes unchanged, five tasks completed, JSON queue zero and four legacy MP4 files present. Writer socket connection passed; Writer and both Stage9 timers active. Old rollback image remains locally available; root-only saved Compose inputs/environment and original-image rollback procedure remain available; rollback was NOT_RUN. No new image build, forced download/recovery, deliberate NAS/DB/settings mutation, other container restart, Writer/Stage9 or Stage11 change occurred. The ordinary library request used its existing read-only NAS inventory path.
- DLDLIB-001 remains IN_PROGRESS across Governance, Downloader and Discovery Writer Safety. Preserve prior DLDWS-001 history and backup policy. User may end maintenance; any restoration of original routes requires a separate closeout step. Continue monitoring within existing task scope.

### DLDLIB-001 DEPLOYMENT RESUMPTION — STOPPED AT SHUTDOWN (2026-10-28 KST)

- User submitted authenticated /api/tasks HTTP 200 with 5 complete and no running/waiting work, zero MP4 JSON journals, and eight original Compose files backed up with matching effective configuration. During the single-user maintenance window the user reconfirmed five completed tasks and committed to submit no new download/retry until notified.
- Read-only checks confirmed container ffc4bef1e013c4e784b96bc219f19f6c5491d22937ad138c378dc0c559d7c3b2, old image sha256:9ceedeba292ae50980e6fb143589b7c0e12d1abf8c34d82fa49de8a5a500402f and library SHA-256 7847786d04ac9af4c533f4163633db837954b5d15f9723b53fe68c50f72ed055. All eight original/backup files matched; stored order and original image ID matched live container. Compose interpolation values were saved exclusively root-only mode 0600 at /opt/missav-dlp-web/backups/dldlib001-compose-inputs-20261028/compose-interpolation.env; original and backup renders matched and 28 compared runtime configuration properties passed. Root-only candidate override changes the image reference only; original rollback command dry-run targeted only the Downloader service.
- The candidate was built from the verified local old-image tag after confirming its ID. The first BuildKit attempt using FROM sha256:... failed to resolve the local image; a local-tag build succeeded. Candidate sha256:dd5d4e96f0292ff931edd8a239387d8de735243d13d942032ac8c8afacce2c77, tag missav-dlp-web:dldlib001-20261028-v1: old image layer prefix unchanged plus one layer; image config identical; isolated no-network read-only import MAX_TITLES=500 and library file SHA-256 fd615dafaa3ae91f39daa4653d7f8ebe55a154be032191bcb4390a75451708ee PASS.
- During the user-confirmed maintenance window, before shutdown the disk tasks file had five completed, SHA-256 27f8d654589a43d9664a132b177fee46f6ac1a88740ef5c8a80c900cb2a447c1; queue JSON count zero; no active child processes. Docker stop with 30-second timeout returned exit 137 and OOMKilled=true; normal shutdown was NOT established, cause/timing of the OOM flag is unknown. After stop, tasks hash/status, zero JSON jobs, settings SHA-256 6c11ebcb949b0ad0c65a74af503bb421b2ee41979d72cde53e84c63b0fe115ee and absence of .*.part.ts were verified. Large legacy MP4 files were not read or deleted.
- Because the required normal shutdown condition failed, candidate deployment was not performed. The same original container was restarted with docker start after the preserved post-stop state was checked: same container ID and old image, running, Flask startup logged; library file remains old SHA; tasks/settings hashes unchanged, five complete, zero queue JSON; Writer service and Stage9 timers active. The old library 503 fix remains unapplied; authenticated library and UI validation NOT_RUN. No new image was attached to production. STARTUP_REPLAY_SAFETY=BLOCKED and ROLLBACK_READY=BLOCKED for a future rollout until the abnormal stop is understood and a normal safe stop/restart can be established; CANDIDATE_IMAGE=PASS; DEPLOY=BLOCKED; LIBRARY_API=NOT_RUN; WEB_UI=NOT_RUN.
- No NAS/Jellyfin/Discovery DB write, task/queue manipulation, backup deletion, Writer/Stage9 change, forced download/recovery or Stage11 change was performed. DLDLIB-001 remains IN_PROGRESS across Governance, Downloader and Writer Safety; original DLDWS-001 approvals and backup policy are retained. The maintenance window can end because the original service was restarted. Next: investigate exit 137/OOM safely without disturbing service, establish normal shutdown evidence, then recheck all time-sensitive gates before any further deployment.

### DLDLIB-001 OPERATIONS PREFLIGHT — BLOCKED (2026-10-28 KST)

- GOVERNANCE_DEPLOY_AUTH=PASS: user-approved operations authorization was validated and fast-forwarded at 172c103b3a5216356d77a36b4094ecaa21eaef8a, then exact SHA/tree fetched back before live checks. User-provided facts remain distinguished from these read-only observations.
- IMAGE_BASELINE=PASS for identity and library code: current running container ffc4bef1e013c4e784b96bc219f19f6c5491d22937ad138c378dc0c559d7c3b2, image sha256:9ceedeba292ae50980e6fb143589b7c0e12d1abf8c34d82fa49de8a5a500402f; /app/teddy_library_api.py SHA-256 7847786d04ac9af4c533f4163633db837954b5d15f9723b53fe68c50f72ed055 equals canonical pre-fix bytes. Runtime image command python teddy_bootstrap.py; restart unless-stopped. Canonical fix SHA-256 fd615dafaa3ae91f39daa4653d7f8ebe55a154be032191bcb4390a75451708ee. The current image is locally present.
- CT108 live read-only evidence: /downloads/.tasks.json has five completed entries, SHA-256 27f8d654589a43d9664a132b177fee46f6ac1a88740ef5c8a80c900cb2a447c1; no MP4 queue .json files, but four large legacy MP4 files in the queue directory are preserved. No ffmpeg/yt-dlp/aria2 process was observed. Running _recover reads only .json jobs, and the worker filters completed/error states via mp4_recovery_hold_reason; auto_retry_monitor selects error statuses. These are observations, not a guarantee about the in-memory download queue. /api/tasks returned HTTP 401 without authentication; no authenticated session or introspection of the running in-memory queue was available.
- STARTUP_REPLAY_SAFETY=BLOCKED: although disk state and code support a low-risk hypothesis, current live in-memory task/queue state was not verified or coordinated with admission at cutover, so an accepted/racing job cannot be ruled out. Running code can update tasks on startup if statuses/fields differ and can delete matching .*.part.ts files; a current read found none. Settings have all default keys and version 3, so the examined migration logic would not currently rewrite settings. Do not infer safe restart from five completed disk records or zero JSON journals alone.
- Compose project/service missav-dlp-web uses eight inputs, including two /tmp files; all were readable. Rendering without the original invocation environment failed because TEDDY_LIBRARY_DELETE_DISCOVERY_WRITER_GID was missing and TEDDY_PUBLIC_ORIGIN unset. A read-only render using the actual running container's environment and group 988 succeeded: service image reference and declared environment values match; 14 mount destinations/source paths/modes match; restart policy and image default command agree. This partial comparison is not a preserved/validated full configuration and rollback procedure.
- ROLLBACK_READY=BLOCKED: old image exists, but no durable exact Compose/environment snapshot or verified rollback procedure and no safe restart/admission proof exists. Do not claim readiness based on image existence. Discovery DB read-only immutable connection returned 252 holdings (WAL was zero at inspection); Writer socket connection succeeded; Writer service and both Stage9 timers were active; generic wrapper uses --skip-media. These are point-in-time observations.
- One diagnostic mistakenly attempted to read every queue-directory file as JSON and the Python process was killed while encountering large MP4 files. It was read-only; subsequent bounded inspection did not reread media bytes. Afterward the container remained running with the same ID/start time, task/settings hashes matched the earlier read, and Writer/Stage9 units remained active. The kill cause and any transient memory pressure were not independently established.
- CANDIDATE_IMAGE=NOT_RUN; DEPLOY=BLOCKED; LIBRARY_API=NOT_RUN; WEB_UI=NOT_RUN. No image build, container replacement/restart, NAS/DB/Jellyfin write, forced job, settings edit, Writer/Stage9 change, backup movement/deletion or Stage11 change was performed. No candidate image ID exists.
- Next: obtain a normal authenticated live task view and a safe, coordinated method/evidence to rule out in-memory queued/in-flight work and concurrent admission at restart, and establish an exact durable Compose/environment snapshot and verified rollback plan. Repeat time-sensitive gates immediately before a separately continued deployment. Keep DLDLIB-001 IN_PROGRESS in all three workstreams; never alter queue/task state or bypass authentication to force a pass. Web UI remains unverified.

### EVIDENCE AND NEXT_DECISION

User approval 2026-10-28 KST; canonical pre-authorization base 30fd1fc7129c33c88beb421fc65ada3adbd6e425. The user's earlier running container, five completed tasks, empty MP4 queue, 252 holdings and HTTP 503 are historical observations, not current proof of restart safety. Proceed only after exact canonical authorization readback and fresh gates. Keep Governance, Downloader and Discovery Writer Safety IN_PROGRESS / DLDLIB-001 after this phase; restore original DLDWS-001 paired routes and Governance INACTIVE / NONE only during a later separate closeout following operational/UI verification.


## HISTORICAL CLOSED TEMPORARY TASK — DLDLIB-001 (2026-10-28)

### OBJECTIVE

Restore the Downloader web file manager's held-library listing with the user-approved minimum title-bound correction. The user explicitly approved temporarily switching Governance, Downloader and Discovery Writer Safety together from their original routing. DLDWS-001 is preserved, not completed or replaced.

### APPROVED_SCOPE

- Governance participation: temporary routing, approval/evidence records and canonical handoff only. Writer Safety participation: shared-routing consistency and Writer invariance only. Downloader owns the library product change.
- Complete and validate registration before product edits. Change only teddy_library_api.py MAX_TITLES from 250 to 500; if needed, update exactly one existing library smoke file. Prove 252 holdings list successfully and 501 remain blocked under the existing bound policy, using isolated fixtures and the existing related smoke.
- Publish scoped governance and product commits to canonical teddy-subtitle-stage11 by normal fast-forward, with exact remote readback. No contract change or new workstream is authorized or needed.

### PROHIBITED_SCOPE

No Docker image build/container replacement/restart, service/timer or Writer socket change, NAS/Jellyfin/operational DB/settings write, download/recovery execution, backup movement/deletion or policy change, Stage9 implementation/operation change, Stage11 change, refactoring, pagination, caching, authentication change, per-title exceptions, filter bypass, or other product behavior changes. Preserve query sorting/search, NAS inventory/path protection and other budgets, subtitle status, Jellyfin and permanent deletion behavior.

### ACCEPTANCE_CRITERIA

Registration preflight and governance structure PASS before coding; 252-item success and 501-item existing-policy rejection plus existing related library smoke PASS; git diff --check PASS; normal canonical fast-forward and exact remote readback. Code/test PASS is not production recovery. DEPLOY=NOT_RUN in this phase.

### EVIDENCE

- User-submitted CT108 diagnosis: missav-dlp-web, Discovery DB /discovery/teddy-discovery.sqlite3 accessible; jav/present=1 holdings=252; runtime MAX_TITLES=250; GET /api/library HTTP 503. Canonical read-only review confirms _build_items raises above MAX_TITLES and listing maps the exception to 503. These runtime observations were supplied by the user, not measured by this coding phase.
- Exact pre-transition canonical base: a7f90446094f6a703d88e5ebb3d3517a8a4ba2f7. Original router and three ACTIVE_WORK documents are recoverable byte-for-byte by that commit and these blob IDs:
- docs/governance/ACTIVE_WORK.md: Git blob 7791163613b2c647ffc16481c6704319d69b98a1
- docs/governance/governance/ACTIVE_WORK.md: Git blob cf424aeddf51775fb009499e125b8765e4f27f44
- docs/governance/downloader/ACTIVE_WORK.md: Git blob c02d122bbff3ff323f13bcb404caac985c68a40c
- docs/governance/discovery-writer-safety/ACTIVE_WORK.md: Git blob 4403afe868fc6847344d48aa95221880468a8f38
- Original live metadata: Governance INACTIVE / NONE, contract 1.0.1, requires governance; Downloader and Discovery Writer Safety IN_PROGRESS / DLDWS-001, contract 1.0.0, requires downloader,discovery-writer-safety. Stage9 IN_PROGRESS / STG9MEDIA-001 and Stage11 IN_PROGRESS / S11-WX011 remain unchanged.
- All original DLDWS-001 objectives, status/approvals, deployment/recovery evidence, candidates, Writer safeguards and backup preservation policy remain preserved below and at the exact pre-transition commit. Earlier live-task statements below are historical while this temporary task is active.

### DLDLIB-001 IMPLEMENTATION RESULT — 2026-10-28

- GOVERNANCE_REGISTRATION=PASS: registration commit b7f129b029b1a54eb63338633fb500ee69f6e63b was published by normal fast-forward and fetched back with exact SHA/tree equality before product edits.
- LIBRARY_FIX=PASS: the only product-code change is teddy_library_api.py MAX_TITLES 250 -> 500. All other NAS inventory budgets, path validation, listing/search/sort/subtitle/Jellyfin/deletion logic are unchanged.
- TESTS=PASS: the existing teddy_library_api_smoke.py now adds isolated real-SQLite/Flask API fixtures: 252 holdings HTTP 200 with 252 returned items; 501 holdings HTTP 503/library_unavailable before any NAS inventory call; fixture DB bytes unchanged by each request. The 252 test reproduced HTTP 503 before the constant change. Existing library API smoke and teddy_library_ui_smoke.py pass; git diff --check passes.
- Test runtime: system Python 3.13 with existing Flask dependencies from /tmp/dl001-py310-testenv-20261019/lib/python3.10/site-packages on PYTHONPATH; -B disables bytecode writes. Default Python lacked Flask and the old Python 3.10 environment lacked its standard library; no operational environment was installed or modified. All test DB/files/NAS/Jellyfin boundaries were isolated fixtures.
- DEPLOY=NOT_RUN; actual production API/UI recovery remains unverified. Governance, Downloader and Writer Safety stay IN_PROGRESS / DLDLIB-001 with the three-workstream requirement. Stage9 and Stage11 are unchanged; DLDWS-001 and backup preservation history remain intact.
- Next operational gate: obtain separate deployment authorization; freshly verify CT108 current image/source/Compose identity, the reviewed one-line product delta and rollback readiness, current task/queue state and Writer/dependency compatibility. Deploy only the authorized Downloader change, then verify authenticated GET /api/library and the web File Management library against current holdings. Do not force downloads/recovery, mutate NAS/DB/settings, or restore routing until the separately approved deployment/UI verification and closeout are complete.

### NEXT_DECISION

After code/test PASS, KEEP all three routes IN_PROGRESS / DLDLIB-001 with governance,downloader,discovery-writer-safety until a separately approved operational deployment and web UI verification are complete. This phase grants no deployment permission. Only a later explicit closeout restores the exact original Governance INACTIVE / NONE and DLDWS-001 paired routing above; never restore prematurely or discard DLDWS-001 history.


## JOINT DEPLOYMENT PARTICIPATION CLOSED — STG9MEDIA-001 (2026-10-28)

The user approved closing the temporary Stage9 deployment overlay using the submitted CT108 measurements. Governance and Stage9 ACTIVE_WORK record the complete attributed evidence: PPPE-446 scheduled completion, actual NAS MP4 size/NFO (769 bytes)/poster.webp (11,010 bytes), and Jellyfin VISIBLE at 2026-10-28T00:02:20+00:00; SNOS-403 and FNS-258 also have completed sidecars and VISIBLE. The user-submitted timer/--skip-media/success logs support bounded deployment closeout; Codex performed only a read-only canonical create-only/no-overwrite source review, not these operational actions.

Original DLDWS-001 IN_PROGRESS / downloader,discovery-writer-safety routing is restored. Its objective, approval state, candidates, deployment/recovery results, all historical evidence and backup preservation policy remain intact. No backup policy is changed and no cleanup task is registered. Stage9 continues independently as STG9MEDIA-001 / IN_PROGRESS; no full-product completion is claimed. Earlier joint instructions below are historical and grant no renewed joint deployment authority. This closeout makes governance/handoff edits only; no product, Writer socket, Stage11, runtime, NAS, DB, Jellyfin or backup mutation occurs. Next decision: proceed only within the original DLDWS-001 approvals and independently authorized tasks.


## HISTORICAL CLOSED JOINT STAGE9 OPERATIONS PARTICIPATION — 2026-10-27

User-approved `STG9MEDIA-001` temporary operational overlay. Preserve existing DLDWS-001 work and history. Deploy the canonical generic Completion Runner `--skip-media` in the CT108 wrapper without altering the 60-second schedule, downloads, MP4 processing, Organizer, metadata recovery, shared locks, or retries. Verify that generic execution excludes Stage9 Media and the dedicated Stage9 route alone owns it. No Downloader source rewrite, forced jobs, Writer socket modification, or unrelated service changes. Local CT108 root is specifically allowed for the dedicated Stage9 service; Synology publisher remains non-admin File Station. Restore `DLDWS-001` paired routing at closure. Exact approval and preflight are recorded in Governance/Stage9.

**Historical metadata normalization (2026-10-23, DLDWS-001):** Only the five unquoted fields above define the live workstream task. Older approvals and execution evidence below remain in this document; their repeated metadata labels are quoted solely so the unchanged governance validator does not mistake historical declarations for live ones. The exact complete pre-normalization file is preserved byte-for-byte at `docs/governance/downloader/history/DLDWS-001_ACTIVE_WORK_before_field_normalization_ac476f4.md` (Git blob `5a4a886596fae7e56ed8a2940a24ce07e6892728`). Future historical entries must quote metadata lines or express them as prose. This changes no task authorization, safety boundary or execution result.

## TEMPORARY JOINT TASK PARTICIPATION — STG9MEDIA-001 (CLOSED 2026-10-26)

Closed on 2026-10-26 after the scoped generic-runner Stage9 opt-out implementation, offline regression checks, and Stage9 candidate promotion. This did not complete or replace DLDWS-001. Its original objective, approved scope, progress, candidate references, and prior evidence remain intact. The live metadata and required workstream set below are restored to `DLDWS-001` / `downloader,discovery-writer-safety`. No Downloader production operation was performed.

## REACTIVATED JOINT PARTICIPATION — STG9MEDIA-001 (CLOSED 2026-10-26)

CLOSED on 2026-10-26 at the NAS least-privilege preflight. No wrapper, service, timer, Downloader operation, or product source was changed. The DLDWS-001 objective, work, progress, candidate references, and all historical evidence remain unchanged; this participation did not complete or replace DLDWS-001.

- Allowed shared boundary: install the already promoted generic Completion Runner with --skip-media in the existing wrapper, retaining the existing 60-second schedule, download, Organizer, metadata-recovery, lock, retry, and error-handling behavior.
- Allowed operational checks: verify that this generic route invokes zero Stage9 Media functions after the opt-out, without forcing a download, Organizer run, or recovery.
- Prohibited: modify Downloader download/MP4 policy, the DLDWS-001 candidate/evidence, Writer socket implementation, or unrelated service/timer behavior.
- The single integrated user approval and safety conditions are recorded in Governance ACTIVE_WORK and the Stage9 reactivation record; original DLDWS-001 approval history remains in this file.

## CLOSED SHARED PARTICIPATION — STG9MEDIA-001 (BLOCKED 2026-10-26)

The user approved a temporary four-workstream Stage9 transition. This routing overlay does not complete, replace, or rewrite DLDWS-001; its objective, candidate, status history, and evidence below remain preserved. Downloader participation is limited to the already promoted `--skip-media` generic-runner boundary and verifying that existing download, MP4, Organizer, and metadata-recovery behavior remains intact.

The one-time joint activation was read back, but the transition stopped before any operational mutation because no trusted authenticated DSM provisioning path was available for a restricted non-administrator NAS publisher. The generic wrapper, schedule, downloads, MP4 behavior, Organizer, metadata recovery, and all DLDWS-001 artifacts were unchanged. Original Downloader routing is restored.

## CLOSED STG9MEDIA-001 OBJECTIVE

Preserve the ordinary Downloader path while removing Stage9 Media work from the generic scheduled invocation, and participate only in the shared Stage9 transition boundaries authorized here.

## CLOSED STG9MEDIA-001 APPROVED_SCOPE

- Verify and operationally apply the already promoted generic Completion Runner `--skip-media` option in the current wrapper, retaining the existing 60-second schedule and all non-media behavior.
- Verify the Stage9 dedicated execution path does not call download, MP4, Organizer execution, or metadata-recovery work.
- Review only the shared Stage9 source/transport boundary and offline checks needed for the dedicated NAS metadata publisher; do not change Downloader download/MP4 logic.
- Preserve DLDWS-001 objective, progress, candidates, and all evidence. No Writer socket implementation, service, socket, or data changes are part of this participation.

## CLOSED STG9MEDIA-001 PROHIBITED_SCOPE

- No general download, MP4, retry, queue, storage, Organizer, or metadata-recovery policy change or forced execution.
- No change to DLDWS-001 candidate/evidence, Writer socket implementation/service, Stage11, or unrelated services/timers.
- No product source push outside the authorized Stage9 shared promotion, no broad NAS permissions, and no existing media overwrite.

## CLOSED STG9MEDIA-001 ACCEPTANCE_CRITERIA

- Generic Runner with `--skip-media` makes zero Stage9 calls while preserving prior non-media call order and behavior in offline and live wrapper checks.
- Exactly one Stage9 Media scheduling owner remains after cutover; ordinary Downloader timer/schedule is retained.
- Downloader and DLDWS-001 records/candidates/evidence remain intact, with no unrelated operational work run.

## CLOSED STG9MEDIA-001 EVIDENCE

- User approval received 2026-10-26 KST. Activation base and current remote SHA: `9c89efe29c5b9af7b5cc70aff305738a9723d2c2`.
- Existing generic-runner opt-out and dedicated-runner promotion `43fa8c034d4c6198507a2e7138829b6f3f6cfc15` are canonical; reuse rather than re-promote.
- Full operational evidence and any safe-stop finding will be appended without replacing DLDWS-001 evidence.

## CLOSED STG9MEDIA-001 NEXT_DECISION

Continue only within the shared transition while all scope and preservation gates pass; at closure restore the original DLDWS-001 routing and exact required-workstream set.

## OBJECTIVE

Coordinate with Discovery Writer Safety to investigate the Writer smoke failure that blocks the DL-001 Docker build candidate, while preserving the existing Downloader implementation candidate, its download/MP4/ENOSPC goals, and all existing evidence.

## APPROVED_SCOPE

- Read-only compare the preserved DL-001 candidate and DWS-001 B-option candidate, identify the Writer smoke failure mechanism, and distinguish inode reuse from an unsafe active-socket path replacement or unlink.
- Reuse verified DWS-001 B-option findings without copying or overwriting either existing candidate wholesale.
- Preserve the DL-001 download-concurrency, globally serialized MP4, ENOSPC, fragment-retention, and offline-smoke work recorded in the archived DL-001 record.
- Prepare a reviewable proposal for isolated, synthetic offline regression coverage and an isolated Docker build-candidate verification path, including the exact boundaries and expected evidence.
- Keep every Writer active-socket, ownership, mode, collision, and path-replacement safety assertion. A failing regression must remain visible as a failure.

## PROHIBITED_SCOPE

- This registration execution authorizes no product-code or test edits, no product-specific test execution, and no Docker build. A later execution must explicitly authorize any such work and name its candidate/worktree and validation boundary.
- Do not remove, weaken, skip, mock away, or rewrite a failing safety check to manufacture a pass.
- Do not modify the existing dirty DL-001 worktree or the DWS-001 B candidate; preserve both as evidence.
- Do not run real downloads/retries/recovery, alter `.parts`, TS/MP4 files, task state, NAS/Jellyfin, production services, Writer sockets, or Stage11 artifacts.
- No deployment or operational changes. Do not reset, clean, rebase, merge, or force-push.

## ACCEPTANCE_CRITERIA

- The Writer smoke root cause is tied to exact candidate source and test evidence; inode reuse possibility is reported separately from any observed unsafe socket-path replacement.
- Existing DL-001 work and DWS-001 B-option candidate remain intact and independently identifiable.
- A proposed offline test matrix retains active-listener, replacement, ownership, mode, cleanup, and restart protections; all unknown outcomes remain UNKNOWN.
- Any future code/test or Docker candidate validation is explicitly authorized before execution, isolated from production, and reported independently from product or operational readiness.
- After the separate Governance closure, Downloader and Discovery Writer Safety both show `IN_PROGRESS / DLDWS-001`, contract version `1.0.0`, and exactly `downloader,discovery-writer-safety` in `REQUIRES_WORKSTREAMS`; no Stage11 field or artifact changes.

## EVIDENCE

- The complete prior `DL-001` active record, including its objectives, constraints, candidate references, test evidence, and unresolved items, is preserved byte-for-byte in `docs/governance/history/DLDWS-001-registration-base-34dede0/downloader-ACTIVE_WORK.md` (base blob `c336f560c6759cb6447309d0bac5826af0f5dac9`).
- The preserved DL-001 candidate is recorded at HEAD `30fb83e1c6b2a80eee67cef5bac8192bf6fa719b` in `/tmp/downloader-dl001-implementation-20261017`; its worktree is dirty and must not be changed. Its two isolated Python 3.10 synthetic smoke scripts previously passed, but the full Docker build remains NOT_RUN.
- The recorded DL-001 Writer smoke contains stronger socket-type, `0660` mode, and effective-UID checks in two cases, but retains a third nondeterministic `replacement_identity != stale_race_identity` assertion. Exact safe integration remains unverified.
- The DWS-001 B candidate `b0831048b3788b9a86a180f040b0152145a079c7` has separate offline evidence recorded in the paired workstream. That evidence does not establish DL-001 integration or Docker build success.
- The registration-phase commit `6014164c395be31fe4bb30c32062e1a3be08d37f` was read back with Governance, Downloader, and Discovery Writer Safety participating. After the separately verified Governance closure, this DLDWS-001 task requires only Downloader and Discovery Writer Safety.
- Registration preflight at base `34dede0af5bc205ff11af4275727e11627de680b` passed for the existing DL-001 task; baseline did not run the Docker build.

## PREVIOUS_STAGE_NEXT_DECISION

After exact remote registration readback, perform a read-only, SHA-pinned comparison of the Writer smoke paths and document the failing assumption and proposed isolated regression matrix. Request explicit execution authorization before editing/running tests or building a Docker candidate.


## SEPARATE APPROVED EXECUTION — Writer socket-activation production transition

APPROVAL_DATE: 2026-10-19
AUTHORIZATION: Explicit user approval in the DLDWS-001 Writer operations transition request.
EXECUTION_STATUS: BLOCKED_PREFLIGHT; the existing missav-dlp-web client container is exited (137), so its approved client-health path is unavailable. No Writer operations were changed.

This is a separately approved, one-time DLDWS-001 execution phase. It authorizes only transition of the Discovery Writer service to the exact socket-activation candidate and read-only client health validation. It does not authorize the Downloader Docker deployment or any download recovery.

### AUTHORIZED_SCOPE

- Use only the immutable Writer package candidate at `/tmp/dldws001-writer-release-package-20261019`, with entry-point SHA-256 `709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d`. Verify all six package files against `PACKAGE_MANIFEST.tsv`.
- Stage those files only at `/opt/missav-dlp-web/teddy-library-discovery-writer/releases/sha256-709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d/`. Do not overwrite an existing release; any mismatch is a stop condition.
- Use only `/tmp/dldws001-systemd-ops-candidate-20261019/units/teddy-library-discovery-writer.socket` and `units/teddy-library-discovery-writer.service.d/30-systemd-socket-activation.conf` for the systemd transition.
- After all preflight checks pass and backups are verified, stop the existing Writer service, confirm its process and listener have exited, remove only the confirmed-stale exact Writer socket pathname if required, install the two candidate unit files, run static verification and `daemon-reload`, enable and start the socket unit before the Writer service, and preserve the existing Writer service enabled state.
- Perform only read-only service/socket inspection and read-only Writer health requests, including through the existing Docker client path. Keep the current service identity, group access, and Downloader container unchanged.
- If any required preflight, backup, or post-transition check is UNKNOWN or fails, stop before the first service stop or follow the approved rollback procedure. If safe socket ownership or liveness is uncertain at any point, do not unlink it; use `BLOCKED_MANUAL_RECOVERY`.

### REQUIRED_PREFLIGHT_AND_BACKUP

Before stopping the service, verify and preserve: current service health; effective ExecStart, user/group and all drop-ins; service/socket enablement and active state; Writer socket and parent directory ownership, modes, and listener identity; client GID 988 and read-only socket mount; absence of in-flight Writer work; all six package hashes, import and `--help`; candidate unit syntax and merged-setting compatibility; previous release and service files. Store exact unit/drop-in copies, metadata, and hashes in a restricted operations backup location and verify the restoration commands before proceeding. Any unverifiable item blocks the transition.

### ACCEPTANCE_AND_BOUNDARIES

- Writer service is active with the pinned SHA release and `--systemd-socket`; the socket unit is listening with `Accept=no` and FD name `writer`.
- Socket is `root:teddy-library-discovery-writer`, mode `0660`; parent directory is mode `0750`; the existing GID 988 client path can complete a read-only health request.
- Existing Writer health succeeds locally and through the existing client path; logs show no startup error or socket path replacement/deletion issue.
- On any failed required check, stop the new units safely, restore the backed-up units, drop-ins, prior ExecStart and service/socket enabled and active state, and verify prior client health. Never force-remove an active or uncertain socket.
- This one-time approval overrides only earlier registration-phase prohibitions against the exact Writer service, socket, systemd, and read-only health actions listed above. It does not authorize Downloader container replacement/restart, downloads/retries/recovery, DB writes, changes to `.parts`, TS/MP4, NAS/Jellyfin, Stage11, existing DL-001/DWS-001 candidates, or unrelated product code; all other prior boundaries remain in force.
- No Docker build or product Git merge is part of this operations transition.

## NEXT_DECISION

Resume only after separate explicit authorization makes the existing client-health path available for read-only validation. Then repeat the full preflight and verify the restricted rollback backup. Do not stop the Writer service until every preflight item and rollback path passes.

## SEPARATE APPROVED EXECUTION — one-time isolated Docker Writer health probe

APPROVAL_DATE: 2026-10-19
AUTHORIZATION: Explicit user approval in the DLDWS-001 one-time isolated Docker Writer health probe request.
EXECUTION_STATUS: AUTHORIZED; the separate Writer production transition remains BLOCKED_PREFLIGHT.

This separate approval authorizes creation and removal of exactly one temporary, isolated Docker client container for exactly one read-only health request to the existing Writer socket. It does not authorize starting, restarting, or replacing the existing missav-dlp-web container, changing the Writer service or socket, or resuming the production transition.

### AUTHORIZED_SCOPE

- Before the probe, verify the existing missav-dlp-web container is still exited; record its exact image ID, Config.User, GroupAdd, and socket mount; verify that exact image is already local and has no unexpected declared VOLUME.
- Verify the Writer service remains active and health-ready, the socket and parent directory ownership and modes, and that the unique probe container name is unused.
- Use only the exact local image ID referenced by the existing exited container. Do not build or pull an image.
- Run one docker run --rm temporary container with network disabled, a read-only root filesystem, UID:GID 65534:65534, supplementary GID 988, all capabilities dropped, no-new-privileges, 128 MiB memory, 16-process limit, 0.5 CPU limit, and a 15-second outer timeout.
- Bind-mount only /run/teddy-library-discovery-writer into the same path as read-only. Do not copy the existing container's volumes or environment. Override its entrypoint and command to run only Python standard-library code with bytecode generation disabled.
- Send exactly one newline-terminated request: {"protocol_version":1,"operation":"health"}. Bound connection/read time and response size. Accept only protocol_version 1 and status READY.
- Do not issue preflight_holding, mark_absent, or any database mutation request. Remove the temporary container automatically and verify its removal and that existing operational resources remain unchanged.

### PROHIBITED_SCOPE

- Starting, restarting, or modifying the existing missav-dlp-web container.
- Creating any additional container, building or pulling images, or changing Writer service/socket/systemd configuration.
- Downloads, retries, recovery, database writes, changes to download files, NAS/Jellyfin, or Stage11.
- Treating this isolated probe as existing-client health or as clearance for Writer production deployment.

This one-time approval overrides only prior prohibitions to the extent required for the single isolated Docker health probe above. All other boundaries remain in force.

### PRIOR EXECUTION RESULT — first isolated Docker attempt

RESULT: FAIL_BEFORE_REQUEST; HEALTH_RESPONSE: NOT_RUN.

The single prior attempt exited with code 127 because the image did not contain /usr/bin/python3. The Python process never started, so no socket connection or health frame was sent. The --rm container was removed. The existing missav-dlp-web container remained exited (137), and the Writer service and socket metadata were unchanged.

## SEPARATE APPROVED EXECUTION — one-time PATH-python Docker Writer health recheck

APPROVAL_DATE: 2026-10-19
AUTHORIZATION: Explicit user approval in the DLDWS-001 Docker Writer Health one-time recheck request.
EXECUTION_STATUS: PASS; one-time isolated health returned READY; Writer production transition remains BLOCKED_PREFLIGHT.
REEXECUTION_COUNT: exactly one retry is authorized after the prior entrypoint failure.

This authorization covers only one isolated Docker client run against the existing Writer socket. It does not authorize starting or changing the existing missav-dlp-web container, changing Writer operations, or resuming production transition.

### AUTHORIZED_SCOPE

- Use only the already-local image ID sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f referenced by the existing missav-dlp-web container. Do not build or pull.
- Before execution, confirm the existing container remains exited, the exact image ID and PATH, GroupAdd 988 and read-only Writer socket mount, Writer service/PID and health, socket metadata, and absence of a probe-name collision or leftover prior temporary container.
- Run exactly one docker run --rm with network none, read-only root filesystem, UID:GID 65534:65534, supplementary GID 988, all capabilities dropped, no-new-privileges, 128 MiB memory, PIDs 16, CPU 0.5, and a 15-second total time limit.
- Bind-mount only /run/teddy-library-discovery-writer at the same path read-only. Do not inherit the existing container's volumes or environment. Set PYTHONDONTWRITEBYTECODE=1.
- Explicitly override the image entrypoint to python and the command to a Python standard-library -c program; do not execute the image's default CMD python teddy_bootstrap.py or import application/bootstrap code.
- Send exactly one newline-terminated request: {"protocol_version":1,"operation":"health"}. Limit socket I/O to 5 seconds and response size to 4096 bytes. Accept only protocol_version 1 and status READY.
- Do not issue preflight_holding, mark_absent, or any database mutation request. Rely on --rm and verify the temporary container is absent afterward; confirm the existing container and Writer service/socket state are unchanged.
- If this single retry fails or cannot start, stop without another attempt. A successful isolated probe does not establish health through the existing missav-dlp-web container and does not clear WRITER_DEPLOYMENT=BLOCKED_PREFLIGHT.

### PROHIBITED_SCOPE

- Starting, restarting, replacing, or modifying the existing missav-dlp-web container.
- Creating any additional container, building or pulling images, or changing Writer service/socket/systemd configuration.
- Downloads, retries, recovery, database writes, file cleanup, NAS/Jellyfin, or Stage11 changes.
- Treating this probe as production readiness or automatically resuming Writer transition.

This approval overrides only prior prohibitions to the extent needed for the single PATH-python Docker health recheck. All other boundaries remain in force.

### EXECUTION RESULT

RESULT: PASS; DOCKER_SOCKET_PROBE: PASS; HEALTH_RESPONSE: READY; TEMP_CONTAINER_CLEANUP: PASS.
IMAGE_ID: sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f
PROCESS_IDENTITY: UID:GID 65534:65534; supplementary groups included GID 988.
HEALTH_FRAME_COUNT: 1; protocol_version: 1; status: READY.
EXISTING_CONTAINER: missav-dlp-web remained exited (137), unchanged.
WRITER_STATE: service PID and socket path/inode/ownership/mode unchanged.
WRITER_DEPLOYMENT: BLOCKED_PREFLIGHT; this probe does not authorize or resume production transition.

## SEPARATE APPROVED EXECUTION — Writer socket-activation final production transition

APPROVAL_DATE: 2026-10-19
AUTHORIZATION: Explicit user authorization in the final DLDWS-001 Writer operations transition request.
EXECUTION_STATUS: AUTHORIZED; preflight pending; no production operation has started.
PRIOR_BLOCK_OVERRIDE: The user accepts the previously passed read-only host GID 988 health check and previously passed isolated Docker health probe as substitutes only for health through the exited missav-dlp-web client before transition. This does not waive any other required preflight or rollback check.

This is a one-time DLDWS-001 Writer operations phase. The existing task remains active in Downloader and Discovery Writer Safety with contract version 1.0.0 and `REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety`. This approval supplements the earlier transition record; it does not erase its `BLOCKED_PREFLIGHT` evidence or authorize general Downloader validation.

### PINNED_CANDIDATES

- Writer package source: `/tmp/dldws001-writer-release-package-20261019`; verify all six manifest entries and their SHA-256 values. The entry-point SHA-256 is `709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d`.
- Immutable target release: `/opt/missav-dlp-web/teddy-library-discovery-writer/releases/sha256-709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d/`. Do not overwrite an existing file or release; a mismatch blocks the transition.
- systemd candidates: `/tmp/dldws001-systemd-ops-candidate-20261019/units/teddy-library-discovery-writer.socket` and `units/teddy-library-discovery-writer.service.d/30-systemd-socket-activation.conf` only. Their installation targets are `/etc/systemd/system/teddy-library-discovery-writer.socket` and `/etc/systemd/system/teddy-library-discovery-writer.service.d/30-systemd-socket-activation.conf`.
- The existing `missav-dlp-web` container must remain exited and unchanged. It is not the Writer client-health test target and must never be started, restarted, replaced, or modified in this phase.

### REQUIRED_PREFLIGHT_AND_BACKUP

Before the first Writer service stop, verify all of the following: the existing Downloader container remains exited with the pinned local image; current Writer service health is READY; effective ExecStart, process identity, group, all drop-ins, enablement and active states; socket path and parent ownership, modes, and listener identity; no in-flight Writer request or work; all six package hashes; merged systemd candidate compatibility; and the previous release and rollback path. Reuse the earlier successful host and isolated Docker health results only for the direct existing-client health condition. The full application integration test remains NOT_RUN.

Before stopping Writer, copy the exact existing unit/drop-in files and required prior-release references into a restricted operations backup location. Record hashes, ownership/modes, enabled/active states, prior ExecStart, and socket metadata. Read the backup back and verify the rollback commands and paths. If any item is missing, unreadable, or uncertain, do not stop Writer and report `BLOCKED_PREFLIGHT`.

### AUTHORIZED_SCOPE

- Stage only the six verified package files in the pinned immutable release path and verify the installed SHA-256 values.
- After every preflight and backup check passes, stop the existing Writer service, confirm the old process and listener have exited, and inspect the exact existing socket pathname. Remove only that exact file if it is conclusively stale and no active listener exists. Never delete an active or uncertain socket.
- Install only the two pinned systemd files, run static verification, perform `daemon-reload`, activate/listen on the socket unit, and start the Writer through the approved socket-activation configuration. Preserve the existing Writer service automatic-start policy.
- Verify the running release SHA/path, `--systemd-socket`, socket FD name `writer`, `Accept=no`, service/socket active state, socket owner/group/mode, parent mode, local read-only Writer health, logs, and socket path stability.
- After transition, run exactly one isolated Docker health probe using only image `sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f`: `--rm`, `--network none`, `--read-only`, UID:GID `65534:65534`, supplementary GID `988`, all capabilities dropped, `no-new-privileges`, 128 MiB memory, 16 PIDs, 0.5 CPU, 15-second outer timeout, bytecode disabled, and only `/run/teddy-library-discovery-writer` mounted read-only. Override the entrypoint to `python`; never run the image's default bootstrap command. Send exactly one newline-terminated `{"protocol_version":1,"operation":"health"}` frame, accept only protocol version 1 and `READY`, and confirm `--rm` cleanup. No retry is authorized.
- If any post-transition check fails, perform only the recorded rollback. If listener state or socket ownership is uncertain, do not unlink; report `BLOCKED_MANUAL_RECOVERY`.

### PROHIBITED_SCOPE_AND_ACCEPTANCE

- No starting, restarting, replacing, or modifying the existing `missav-dlp-web` container; no Downloader image deployment or build.
- No download, retry, recovery, `.tasks.json`, `.parts`, TS/MP4, database, NAS/Jellyfin, Stage11, or existing DL-001/DWS-001 candidate changes.
- No product code/test changes, unrelated service changes, or full Downloader application validation. Actual application integration remains `NOT_RUN` even if the isolated Docker health request passes.
- This one-time approval overrides only the prior block on using the successful host and isolated Docker health evidence in place of direct health through the exited existing Downloader client, and the earlier prohibition on the exact Writer service/socket/systemd transition and one post-transition isolated Docker health probe defined above. All other boundaries remain in force.
- Success requires all pinned files, preflight and backup checks, Writer/systemd/socket checks, local health, and the single post-transition isolated Docker health readback to pass. A successful Writer transition does not establish Downloader product or container health.

## NEXT_DECISION

Proceed only while both workstream copies contain this exact approval section and the full preflight plus verified rollback backup pass. On success, stop after reporting Writer results; keep the Downloader container exited and the full Downloader application integration explicitly NOT_RUN.

## PRIOR EXECUTION RESULT — Writer socket-activation final production transition (2026-10-19)

RESULT: FAIL; SYSTEMD_SOCKET: PASS_DURING_ATTEMPT; WRITER_HEALTH: READY_DURING_ATTEMPT; DOCKER_HEALTH: FAIL; ROLLBACK: PASS.

The candidate socket-activation service was started and passed its local Writer health and socket checks. The one post-transition isolated Docker probe sent an incorrectly escaped frame; the Writer returned `PROTOCOL_INVALID` before request dispatch. This was a probe framing failure, not evidence that the candidate health operation reached the database. The temporary Docker container was removed. The existing `missav-dlp-web` container remained exited (137) with image `sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f`.

The approved rollback stopped the candidate service and socket, verified that no listener remained and that the exact socket pathname was stale, removed only `/run/teddy-library-discovery-writer/writer.sock`, removed the candidate socket unit and service drop-in, and restored the prior direct-mode service configuration and enabled state. The prior Writer service was active again with local health READY; the socket-activation unit is not installed. The six-file candidate release remains staged at its pinned release path but is unused. The restricted rollback backup at `/var/backups/dldws001-writer-transition-20261019` was preserved and read back. No database write, download operation, or download-data change occurred.

## SEPARATE APPROVED EXECUTION — corrected one-time Docker Writer health probe

APPROVAL_DATE: 2026-10-19
AUTHORIZATION: Explicit user approval in the DLDWS-001 Docker Health newline-fix and one-time recheck request.
EXECUTION_STATUS: PASS; the corrected frame preflight and single isolated Docker health probe passed; Writer production transition remains rolled back and is not authorized to resume.

This is a separate, single read-only health probe against the existing Writer socket. It supplements the prior failed transition and successful rollback evidence without changing either result. It does not authorize another Writer transition attempt.

### AUTHORIZED_SCOPE

- Before execution, read-only verify the canonical task authorization, the existing `missav-dlp-web` container is still exited (137), the exact local image ID is `sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f`, the old direct-mode Writer is active and health READY, the socket permissions permit supplementary GID 988, and no temporary probe container/name collision remains.
- Generate the sole request payload using `json.dumps({"protocol_version": 1, "operation": "health"}, separators=(",", ":")).encode("utf-8") + bytes([10])`. Before any socket connection, verify exact payload bytes, final byte 10, and exactly one byte 10. Use the same Python source for local frame-only preflight and the Docker probe; the local preflight performs no socket I/O.
- Run exactly one `docker run --rm` using only the exact already-local image ID above, with `--network none`, `--read-only`, UID:GID `65534:65534`, supplementary GID `988`, all capabilities dropped, `no-new-privileges`, 128 MiB memory, 16 PIDs, 0.5 CPU, 15-second outer timeout, and bytecode generation disabled. Bind-mount only `/run/teddy-library-discovery-writer` read-only at the same path.
- Explicitly use `--entrypoint python` and only standard-library `-c` code. Do not run the image's default bootstrap command or copy the existing container's environment, volumes, or settings.
- Send exactly one `sendall(payload)`, with a five-second socket I/O timeout and maximum response size 4096 bytes. Require a newline-terminated response with `protocol_version == 1` and `status == "READY"`. Do not retry on any failure.
- Verify the temporary container is removed and the existing container, Writer PID, socket metadata, and systemd state remain unchanged after the probe.

### PROHIBITED_SCOPE

- No Writer service/socket/systemd changes or socket-activation transition retry.
- No starting, restarting, replacing, or modifying the existing `missav-dlp-web` container; no Docker build or pull and no additional probe container.
- No database mutation, downloads/retries/recovery, `.tasks.json`, `.parts`, TS/MP4, NAS/Jellyfin, or Stage11 changes.
- A successful health probe does not establish full Downloader application integration and does not authorize resuming Writer production transition.

This approval overrides only prior prohibitions to the extent required for this single corrected isolated Docker health probe. All other boundaries remain in force.

### EXECUTION_RESULT

FRAME_PREFLIGHT: PASS. REQUEST_FRAME_HEX: `7b2270726f746f636f6c5f76657273696f6e223a312c226f7065726174696f6e223a226865616c7468227d0a`; final byte 10; newline count 1. Frame preflight made no socket connection.
HOST_WRITER_HEALTH: READY. DOCKER_HEALTH: READY; exactly one `docker run` with the pinned image returned `{"protocol_version":1,"status":"READY"}`. TEMP_CONTAINER_CLEANUP: PASS.
EXISTING_CONTAINER: `missav-dlp-web` remained exited (137) with the pinned image. WRITER PID 43713, socket path/inode/owner/group/mode, parent-directory metadata, and systemd socket-unit state were unchanged. No Writer transition was retried; no database-mutation request or download operation was sent.
WRITER_DEPLOYMENT: ROLLED_BACK_UNCHANGED. This probe does not establish full Downloader application integration or authorize resuming the production transition.

## SEPARATE APPROVED EXECUTION — final Writer operations transition retry (one time)

APPROVAL_DATE: 2026-10-19
AUTHORIZATION: Explicit user approval in the DLDWS-001 Writer operations final one-time retry request.
EXECUTION_STATUS: PASS; the single authorized Writer transition and its one post-transition Docker health check passed.
RETRY_LIMIT: Exactly one transition attempt; consumed. Preserve the prior transition failure and rollback, and the corrected Docker health PASS recorded above.

This is a separately approved Writer-only operations attempt. It does not authorize Downloader container startup, deployment, rebuild, download work, database writes, or Stage11 changes. Publish this approval in both workstreams and verify exact remote readback before any Writer service stop.

### PINNED_CANDIDATES

- Writer package: `/tmp/dldws001-writer-release-package-20261019`; entry-point SHA-256 `709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d`. The six-file package manifest and installed immutable release must match exactly. Do not recopy matching files or overwrite any mismatch.
- Installed release: `/opt/missav-dlp-web/teddy-library-discovery-writer/releases/sha256-709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d/`.
- systemd candidates: `/tmp/dldws001-systemd-ops-candidate-20261019/units/teddy-library-discovery-writer.socket` and `/tmp/dldws001-systemd-ops-candidate-20261019/units/teddy-library-discovery-writer.service.d/30-systemd-socket-activation.conf` only.
- Docker health image: `sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f`; the existing `missav-dlp-web` container must remain exited and unchanged.
- Reuse only the previously passing Python source `/tmp/dldws001-health-client-20261019.py`, SHA-256 `b2fe18b32631e8b6f0ccc2e8026c29649c87d6e50b032253d7b58b29bceb12ee`, and the prior validated argument array recorded below. Do not rewrite its frame generation or build a shell-escaped substitute.

### REQUIRED_PREFLIGHT_AND_BACKUP

- Confirm current Writer service health, effective ExecStart, identity, drop-ins, enablement/active state, listener, socket and parent metadata, GID 988 access, absence of in-flight work, and unchanged exited Downloader container.
- Verify all six package files and hashes against the manifest. If the immutable installed release already matches, leave it in place; a mismatch blocks without overwrite.
- Verify the exact two systemd candidates and static syntax. Inspect and read back the existing rollback backup at `/var/backups/dldws001-writer-transition-20261019`; do not overwrite it.
- Record the current live service/systemd/socket state in a new restricted, non-existing backup path if it differs from the existing rollback backup. Read back the copies, hashes, metadata, and restoration procedure. Do not stop Writer until rollback is verified.
- Before stopping Writer, compile the pinned health source without socket I/O and assert the exact frame hex `7b2270726f746f636f6c5f76657273696f6e223a312c226f7065726174696f6e223a226865616c7468227d0a`, final byte 10, and one newline byte. Verify the probe container name is free and the exact image is local.

### AUTHORIZED_SCOPE

- After canonical approval readback and every preflight/backup check passes, perform exactly one transition using only the pinned package and two systemd files. Preserve existing service automatic-start policy. Never remove a socket with an active listener or uncertain identity.
- Verify service health, running file SHA, `--systemd-socket`, active/listening socket unit, `FileDescriptorName=writer`, `Accept=no`, socket `root:teddy-library-discovery-writer` mode `0660`, and parent mode `0750`.
- After those checks, run exactly one isolated Docker health probe using the pinned image and the unchanged source SHA above. Reuse this validated argument array: `timeout --signal=TERM --kill-after=1s 14s docker run --rm --name dldws001-health-newline-20261019 --network none --read-only --user 65534:65534 --group-add 988 --cap-drop ALL --security-opt no-new-privileges --memory 128m --memory-swap 128m --pids-limit 16 --cpus 0.5 --env PYTHONDONTWRITEBYTECODE=1 --mount type=bind,source=/run/teddy-library-discovery-writer,target=/run/teddy-library-discovery-writer,readonly --entrypoint python sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f -c <the exact pinned source>`. The source sends one `sendall(payload)`, uses a five-second socket timeout and 4096-byte response limit, and accepts only protocol 1 READY. Verify automatic temporary-container cleanup.
- If a post-transition check fails, use the verified current-state backup to perform the specified rollback once; never retry the transition. If socket state is uncertain, stop and report `BLOCKED_MANUAL_RECOVERY` without unlinking.

### PROHIBITED_SCOPE

- Do not start, restart, replace, or modify the existing `missav-dlp-web` container. No Docker image build, pull, or Downloader deployment.
- No downloads, retries, recovery, `.tasks.json`, `.parts`, TS/MP4, database writes, NAS/Jellyfin, or Stage11 access/change.
- No product code or test changes, no edits to protected DL-001/DWS-001 candidates, no unrelated service/systemd changes, and no second transition attempt.
- The passed isolated health request does not prove full Downloader application integration.

This one-time approval overrides only the earlier block against retrying the exact Writer transition and its defined post-transition Docker health check. All other boundaries remain in force.

### EXECUTION_RESULT

WRITER_DEPLOYMENT: PASS. SYSTEMD_SOCKET: PASS. WRITER_HEALTH: READY. DOCKER_HEALTH: READY. ROLLBACK: NOT_NEEDED.
FRAME_HEX: `7b2270726f746f636f6c5f76657273696f6e223a312c226f7065726174696f6e223a226865616c7468227d0a`; final byte 10; newline count 1. The previously validated source SHA-256 `b2fe18b32631e8b6f0ccc2e8026c29649c87d6e50b032253d7b58b29bceb12ee` was reused unchanged for the frame-only preflight and exactly one Docker `run`; response was protocol 1 READY and the temporary container was removed.
WRITER_SHA256: `709999d4c10701a284a9e96f7facdf3b41ac3179fd5bf944c6cb8bf400fbf83d`. All six installed release files matched the package manifest; no recopy was needed.
The service is active on the pinned `--systemd-socket` release; the socket unit is enabled and listening with `Accept=no`, `FileDescriptorName=writer`, and socket `root:teddy-library-discovery-writer` mode `0660`; parent directory is mode `0750`. Existing service enabled state remains enabled. No startup errors or path replacement markers were found.
The existing `missav-dlp-web` container remains exited (137) with its pinned image. No download, database mutation, or Stage11 operation was performed. Full Downloader application integration remains NOT_RUN.
Operational files changed: `/etc/systemd/system/teddy-library-discovery-writer.socket`, `/etc/systemd/system/teddy-library-discovery-writer.service.d/30-systemd-socket-activation.conf`, and the socket enablement symlink. Current-state rollback snapshot: `/var/backups/dldws001-writer-final-retry-20261019` (root-owned mode 0700; file hashes and readback verified). The pre-existing rollback backup remains preserved.

NEXT_DECISION: Stop after this Writer transition. Full Downloader application integration and Downloader container deployment remain outside this approval and require separate authorization.

## SEPARATE APPROVED EXECUTION — isolated Downloader startup validation and minimum safety fix

APPROVAL_DATE: 2026-10-19
AUTHORIZATION: Explicit user approval in the DLDWS-001 isolated startup validation and minimum safety fix request.
EXECUTION_STATUS: AUTHORIZED; no Downloader production deployment is authorized.

This is a separate DLDWS-001 execution phase. It authorizes isolated startup validation against synthetic data and, only if a concrete safety hazard or untestable side effect is confirmed, a minimal fix in a new isolated candidate. It preserves the completed Writer transition result and its evidence. It does not authorize operating the existing Downloader container.

### PINNED_INPUTS_AND_PRESERVATION

- Canonical base: `teddy-subtitle-stage11` at `1a91f4a8ae5785c3a2636e2c481c6b9a670de749`; active shared task remains `DLDWS-001`, contract `1.0.0`, requires `downloader,discovery-writer-safety`.
- Reuse only the existing integration image ID `sha256:c39ae7d47feddeb4c2df4bb6712eb5d61ffb59549c3c7f4ab26b19706d19a827`, tag `missav-dlp-web:dldws001-integration-20261019`, and its context/evidence at `/tmp/dldws001-integration-20261019`. Do not modify, rebuild, retag, or pull this image or context.
- Preserve the production `missav-dlp-web` container and image, `/opt/missav-dlp-web/work`, task/settings files, `.parts`, Writer service/systemd configuration, protected DL-001/DWS-001 candidates, Stage11, NAS, and Jellyfin.
- Create a new unique isolated candidate and synthetic test directory under `/tmp`; record source and output hashes. Do not copy production job names, URLs, secrets, DB state, or real fragments.

### AUTHORIZED_SCOPE

- Inspect the final runtime code in the pinned image and compare it with the integration context, accounting for Docker build-time patches.
- Create only synthetic test data representing four error tasks at retry count 30, `auto_retry=true`, `auto_retry_max=30`, `max_concurrent=2`, synthetic task IDs, fake `.parts` directories, small synthetic TS fragments, and minimum settings.
- Run the pinned image only in a disposable test container with no network, no published ports, no Writer socket/DB/NAS/download-data mounts, nonessential privileges removed, explicit resource and runtime limits, and writable paths restricted to the synthetic test directory. Verify process and temporary-resource cleanup.
- Record startup state changes and side effects: task-state reads/writes, temp cleanup, download/retry workers, MP4 recovery, proxy refresh/external connection attempts, health availability, and synthetic fragment preservation. Distinguish expected file serialization from data loss.
- Apply a minimal change only if the isolated evidence establishes a safety hazard or an untestable side effect. Make it in a separate candidate, preserve default normal startup/download/retry/MP4 behavior, and provide an explicit safe startup/health-only path if needed. Do not alter the pinned image or original integration candidate.
- Run only relevant offline synthetic regressions against the final patched runtime. A separate test-only image layer is permitted; preserve the original integration image tag and ID. Report any gap between the test layer and deployable Dockerfile integration.

### PROHIBITED_SCOPE

- No start/restart/create/recreate of production `missav-dlp-web`; no production image deployment, build, pull, or Compose edit.
- No mount, read, or write of production work data, `.tasks.json`, `.settings.json`, `.parts`, TS/MP4, operational DB, NAS, Jellyfin, Writer socket, or Stage11 data during isolated execution.
- No production downloads, retries, recovery, MP4 work, Writer/systemd changes, protected-candidate changes, or product-code merge/push to the canonical branch.
- Do not weaken, skip, delete, or bypass an existing safety test. If network isolation prevents startup, report the environment limitation rather than declaring a product defect.

### ACCEPTANCE_AND_NEXT_DECISION

- Preserve before/after synthetic task JSON and `.parts` evidence; identify each startup side effect and whether any synthetic data is altered or removed.
- Confirm whether retries/download workers, MP4 recovery, proxy/network activity, and health start; bound conclusions to the tested image and environment.
- If no fix is needed, preserve existing behavior and report `MINIMAL_FIX=NOT_NEEDED`. If a fix is made, show safe-mode behavior and relevant normal-mode regressions pass without changing normal startup semantics.
- Production deployment remains unapproved and requires a separate user decision.

NEXT_DECISION: Review the isolated result and decide separately whether to integrate the opt-in health-only mode into a deployable build. No production deployment is authorized.

### EXECUTION_RESULT — isolated Downloader startup validation (2026-10-19)

ISOLATED_STARTUP_TEST: PASS. The pinned base image and the test-only image's default mode both started with synthetic state and returned HTTP 200; the opt-in health-only mode returned protocol 1 READY. All test processes and temporary containers were cleaned up.
STARTUP_SIDE_EFFECTS: IDENTIFIED. Normal startup rewrites `.tasks.json` through `load_tasks()`/`save_tasks()`, performs legacy `.*.part.ts` cleanup, starts download workers and the retry monitor, creates and starts the MP4 queue recovery worker, and schedules proxy-pool refresh. Under network isolation the refresh completed with zero candidates; SpoofDPI startup failed because the isolated container lacks the required environment. The four synthetic jobs were already at retry limit, so no retry or download ran. The integrated safety patch preserved the eight task-linked `.parts` fragments.
DATA_PRESERVATION: PASS for the tested synthetic state. Safe mode preserved task/settings/proxy state and all fragment hashes byte-for-byte. Normal mode preserved task semantics and fragments; `.tasks.json` bytes changed from expected serialization. No production data was mounted or accessed.
MINIMAL_FIX: APPLIED only in `/tmp/dldws001-startup-validation-complete-20261019/candidate`. The opt-in `TEDDY_STARTUP_MODE=health-only` path returns `/healthz` READY and bypasses task/settings I/O, cleanup, proxy/SpoofDPI/MP4 installation, and download/retry worker startup. With the variable unset, the existing normal startup path remains active.
OFFLINE_REGRESSION: PASS with evidence scope recorded. The test-only image's health-only smoke, MP4 queue smoke (9 groups), and MP4 build verifier passed; the original integration image's DL-001 download safety smoke PASS was reused. A follow-up attempt to rerun that smoke against the final test-only layer stopped before assertions because its helper expects the pre-MP4-patch entrypoint stage; the test was not modified or weakened. See `candidate/evidence/download-safety-smoke-rerun.txt` in the isolated candidate.
TEST_ONLY_IMAGE: `missav-dlp-web:dldws001-startup-guard-test-20261019`, `sha256:2d0ab22770d25652f30919c8f75e3a560958944391ab0b3b021091d8c361c944`. The original integration image remains `sha256:c39ae7d47feddeb4c2df4bb6712eb5d61ffb59549c3c7f4ab26b19706d19a827`; all 470 original context files still match the recorded audit.
DEPLOYMENT_GATE: BLOCKED. The guard exists only in an isolated test-layer candidate and has not been integrated into the deployable Dockerfile. Production deployment remains unapproved.
OPERATIONS: NONE. The production Downloader container remains exited (137); Writer service/configuration, download data, database, NAS/Jellyfin, and Stage11 were not changed.

## SEPARATE APPROVED EXECUTION — deployable health-only integration and final offline regression

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval in the DLDWS-001 deployable health-only Docker integration and final regression request.
EXECUTION_STATUS: COMPLETED; isolated build and final-image regression finished. Production Downloader deployment and operational changes remain unauthorized.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
CANONICAL_BASE: `teddy-subtitle-stage11` at `3f8a4499920e7bd6aa0014de60c10e8a82198063`.

### AUTHORIZED_SCOPE

- Create a new isolated candidate by hash-verifying and copying the preserved 470-file DL-001 integration context. Do not alter its original context, evidence, image tag, or image ID.
- Integrate only the already-validated opt-in `TEDDY_STARTUP_MODE=health-only` changes to `app.py` and `teddy_bootstrap.py` and their minimal Dockerfile build-stage hook. Verify patch order so later Downloader/MP4 patches do not overwrite the guard. Keep unset/default mode behavior unchanged.
- Build one new, uniquely tagged isolated Docker image; record inputs, final runtime source hashes, image ID, and build evidence.
- Run final-image isolated synthetic health-only and normal-startup compatibility checks with network disabled, no published ports, no production/Writer/DB/NAS mounts, and bounded resources. Run the relevant DL-001 safety and MP4 regressions at their correct patch stages; report tests executed on the final image separately from reused historical evidence.
- Preserve every test assertion. If a smoke helper cannot run against the final layer because it expects an earlier patch stage, report the limitation and its stage-correct alternative evidence without disabling or weakening the test.
- Record the execution result in both affected ACTIVE_WORK files and the canonical handoff after validation.

### PROHIBITED_SCOPE

- No start/restart/recreate/replace of production `missav-dlp-web`; no Compose change, operational image replacement, or deployment.
- No real downloads, retries, MP4 conversion, operational data/DB access, Writer service/socket/systemd changes, NAS/Jellyfin changes, or Stage11 changes.
- Do not modify the original integration context/image/evidence, prior health-only candidate, protected DL-001/DWS-001 worktrees, or production data.
- No weakening, skipping, deleting, or bypassing existing tests; no product-code merge/push to the canonical branch.

### ACCEPTANCE_AND_NEXT_DECISION

- Verify all copied source hashes against the preserved integration audit and verify the new final image contains the intended health-only runtime after the full patch chain.
- Verify `/healthz` READY and byte-identical synthetic state in health-only mode; verify default mode retains normal startup and synthetic `.parts` preservation without running a download.
- Report final-image MP4 regression and DL-001 safety regression separately, including exact test stage, results, or remaining incompleteness.
- Production resources remain untouched. A successful candidate build does not authorize production deployment.

NEXT_DECISION: Review the isolated result and decide separately whether to approve an operating backup, rollback and deployment procedure for the exact tested image.

### EXECUTION_RESULT — deployable health-only image (2026-10-20)

CANONICAL_APPROVAL_READBACK: PASS; the separate approval was read back from the canonical branch in both ACTIVE_WORK files before implementation at commit f206ba0e52d8c7280bc5f63e0909aec4dde82553.
DEPLOYABLE_IMAGE_BUILD: PASS; `missav-dlp-web:dldws001-deployable-startup-20261020`, image ID `sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573`.
HEALTH_ONLY: PASS; final-image `/healthz` returned protocol 1 READY, and the synthetic task/settings/proxy/fragment manifest stayed byte-identical. No worker or proxy-pool startup marker appeared.
NORMAL_STARTUP: PASS; final-image HTTP returned 200 with startup mode unset. The four capped synthetic errors retained their task meaning and all eight `.parts` fragments matched; `.tasks.json` bytes changed only through normal serialization. No retry or download ran. Network was disabled; normal startup's proxy refresh attempt could not access the network.
MP4_REGRESSION: PASS; final-image smoke passed all 9 groups with a 256 MiB synthetic `/tmp`.
DOWNLOAD_SAFETY_REGRESSION: PASS at Docker build stage 60/84, immediately after the DL-001 safety patch and before the MP4 patch, where the phase-sensitive existing smoke passed. The final post-patch image also passed the MP4 and final build verifiers; no assertion was removed or weakened.
FINAL_IMAGE_INTEGRITY: PASS; exact build context had 472 files, all 470 source files match the preserved audit, and the only changed original file was Dockerfile. Final runtime source SHA-256: `app.py=5912b09955493ce74919eb0e017f9e09a842e88ef30c778c9bfeee7b73676287`, `teddy_bootstrap.py=0bddf29291379fa01b529429303460f85e7c863887d856e99502d5e2e3ae87d4`, `teddy_entrypoint.py=a538f2087ff6466d60ee750551605087932d041ae1667f11951875fb02022916`, `teddy_mp4_queue.py=85e8078c9aa6f27f3ceae13f9202617d14133fa83a1e3cf06687b558e13a1767`, `teddy_proxy_pool.py=9076e7b1ffd94f7868ea3b80aaa3c226233978d8566b7bcc70f7b4c2afcdf41e`.
DOCKERFILE_REPRODUCIBILITY: NOT_DETERMINISTIC; floating base/uv tags, apt metadata, SpoofDPI main installer and lower-bound Python requirements can resolve differently later. The gate applies to this exact tested artifact; a later rebuild is not covered by these results.
DEPLOYMENT_GATE: READY for this exact image only. The image remains isolated and has not been published or deployed.
OPERATIONS: NONE. Production `missav-dlp-web` remains exited (137); no Compose, Writer, DB, download data, NAS/Jellyfin or Stage11 resource changed. Test containers and synthetic runtime fixtures were removed.

NEXT_DECISION: Review a separate operating backup, rollback and deployment procedure for this exact image. Production deployment still requires its own approval.

## SEPARATE APPROVED EXECUTION — Downloader production backup, rollback, and deployment-plan review

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval in the DLDWS-001 Downloader production backup, rollback, and deployment-plan final review request.
EXECUTION_STATUS: COMPLETED_READ_ONLY_REVIEW; production backup and deployment remain unauthorized.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
CANONICAL_BASE: `teddy-subtitle-stage11` at `0ed3544fa8c944719c22cc8cbbaa3e86b2d36517`.
PINNED_CANDIDATE_IMAGE: `missav-dlp-web:dldws001-deployable-startup-20261020`, `sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573`.

This separate phase authorizes read-only inspection of the pinned local image, existing Downloader container, actual production Compose configuration, Writer integration state, and current data metadata; drafting and limited synthetic validation of backup, deployment, and rollback procedures; and recording the result in both workstream ACTIVE_WORK files and the canonical handoff. It does not authorize creating a production backup, changing production files or settings, stopping/starting/recreating/renaming/removing containers, deploying the candidate image, or changing Writer, DB, download data, NAS/Jellyfin, or Stage11.

### AUTHORIZED_SCOPE

- Confirm canonical identity and the matching DLDWS-001 approval in both required workstreams before operational inspection.
- Read only the exact candidate and current production image metadata; do not tag, pull, rebuild, prune, or delete images.
- Read only the existing container, actual Compose inputs and merged configuration, relevant auto-start configuration, Writer/socket state, and non-secret work-data metadata. Do not print secret values, URLs, task identifiers, or full download listings.
- Assess whether existing container identity can be retained, whether exact Compose/image settings are compatible, current retry/partial-file state, backup feasibility, and rollback boundaries.
- Produce a plan and limited verification evidence without writing to production resources. Existing image build and offline regression PASS evidence is reused and is not rerun.
- Append the final review result to both ACTIVE_WORK files and `docs/handoff/missav-dlp-web/CURRENT_HANDOFF.md`; no product code, contract, router, or Stage11 file may change.

### PROHIBITED_SCOPE

- Production backup creation or restore; any write to `/opt/missav-dlp-web/work`, Compose/env/unit files, task/settings/queue/fragment files, or databases.
- Downloader container start, stop, restart, recreate, rename, remove, or new operational container creation; no candidate image deployment.
- Downloads, retries, recovery, MP4 work, NAS/Jellyfin changes, Writer or systemd changes, Stage11 changes, product-code changes, image build/pull/prune/tag/delete, and Git product merge/push.
- Never treat `TEDDY_STARTUP_MODE=health-only` READY as proof that production task/settings data or Writer integration is safe.
- Do not allow ordinary startup before a verified backup and a task-specific retry/partial-file decision.

### ACCEPTANCE_CRITERIA

- Exact canonical head and approval readback are confirmed before operational inspection.
- Candidate image pin and the existing container/Compose/runtime/data facts are reported with secrets redacted.
- Backup and rollback plans specify source/destination, consistency, capacity/inode, metadata/symlink preservation, readback/restore verification, collision handling, and abort conditions without creating a production backup.
- Any unresolved container-identity, Compose compatibility, data safety, or retry control is reported as a deployment gate, not assumed away.
- Result records `PRODUCTION_BACKUP=NOT_RUN` and `PRODUCTION_DEPLOYMENT=NOT_RUN`; operations remain unchanged.

NEXT_DECISION: Finish the read-only production preflight and produce the plan; any actual backup or deployment requires separate explicit approval.

### EXECUTION_RESULT — Downloader production backup, rollback, and deployment-plan review (2026-10-20)

EXECUTION_STATUS: COMPLETED_READ_ONLY_REVIEW. Production backup and deployment remain unauthorized and NOT_RUN.
DEPLOYMENT_PLAN: BLOCKED; durable backup destination and container-identity decision remain unresolved.
IMAGE_PIN: PASS; exact local candidate tag and image ID match. Existing image ID also remains present.
COMPOSE_COMPATIBILITY: PASS; live three-file Compose configuration resolved using current inspect environment matched the exited container on image, service/name, restart, GID 988, port, all 14 mounts, and all 31 service environment keys; no secret values were recorded.
BACKUP_PLAN: BLOCKED; `/var/backups` shares the source `/dev/loop4` filesystem; `/tmp` is volatile tmpfs and cannot hold a verified archive-plus-restore. No approved separate persistent target was identified.
ROLLBACK_PLAN: BLOCKED; restore data has not been created or verified. Standard Compose image replacement recreates the existing container, so exact container ID preservation is not available in the standard path.
DATA_PROTECTION: UNKNOWN until an independent backup and restore check pass.
PRODUCTION_BACKUP: NOT_RUN. PRODUCTION_DEPLOYMENT: NOT_RUN.

OBSERVED_STATE: existing `missav-dlp-web` container ID `880cf97a6a3dece8e5ea51def22900c3aa41c32c2b73ba8f098c3025d7e9d4ca` remains `exited (137)` on image `sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f`; candidate image is `missav-dlp-web:dldws001-deployable-startup-20261020`, `sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573`. Current production work has 4 ENOSPC-error tasks, each retry count 30; saved settings are `auto_retry=true`, cap 30, concurrency 2; four task-linked `.parts` directories contain 8,637 files / 16,996,662,891 bytes; no orphan parts, loose `.*.part.ts`, or MP4 queue task record was found. These current counts are read-only observations and must be rechecked before any later execution.

COMPOSE_INPUTS (actual order): `/opt/missav-dlp-web/compose.yaml`, `/tmp/e4b-web-image-override.yaml`, `/opt/missav-dlp-web/stage13-ui-24fc73a.override.yaml`. The Downloader service is `unless-stopped`, `58000:5000`, default bridge network, depends on the currently running `gluetun-missav`, and has a read-write `/downloads` bind plus read-only Writer socket mount and GID 988. `docker.service` is enabled/running; no Downloader-specific systemd unit was found. Writer service/socket remains active/listening with systemd socket FD `writer`, `Accept=no`, `0660`, parent `0750`; it was not changed.

BACKUP/DEPLOYMENT PLAN: first obtain an approved separate persistent destination with at least 40 GB free and 20,000 free inodes for archive plus scratch restore verification of the current partial set. After a separate execution approval, hold Docker auto-start in a known state, confirm the container is exited and no process changes `/opt/missav-dlp-web/work`, then archive only `.tasks.json`, `.settings.json`, `.proxy-pool.json`, and all direct-child `.*.parts` with numeric owner, ACL, xattr, sparse-file, and symlink preservation. Save Compose inputs and effective container metadata in a restricted location; do not expose environment values. Verify one archive checksum, private member-count/readback, and extraction into scratch before any ordinary start. Do not use `/var/backups` or `/tmp` for that purpose.

Before normal start, recheck there are no pending/running tasks, all error retries remain at cap, all parts are task-linked, loose temp files are absent, and MP4 queue state is empty. If any task is below retry cap while `auto_retry=true`, or any temp/orphan part exists, hold normal start; use the existing setting only after explicit authorization, or remain blocked. Health-only canary must be a separate data-less/network-disabled container and proves only image liveness. Ordinary startup writes `.tasks.json`, starts download/retry and MP4 recovery workers, may clean temp/orphan files, and may refresh proxies.

For a later approved data transition, add an image-only override after all current Compose files and target only `missav-dlp-web` with `--no-deps --pull never --no-build`; immediately re-render and compare all non-image settings. Compose will stop/recreate the existing service; `--no-recreate` leaves the old image in place. An alternate rename/side-by-side plan has not been validated against the fixed name, project labels, and port; user must decide whether to accept a new container ID or separately approve another tested cutover plan. Rollback must stop the new container, compare against backup, preserve new output/parts, and restore only after proving no conflicting post-start work; never unpack over `/work` wholesale. Recreate the old image by its exact ID and current Compose configuration; Writer remains untouched.

LIMITED_VERIFICATION: `git diff --check` passed for the approval record; synthetic tar archive/restore round-trip preserved state files, synthetic fragment, file mode and symlink. Existing final-image build and offline regression PASS were reused, not rerun.
OPERATIONS: NONE. No production data, container, image, Compose, Writer, DB, NAS/Jellyfin, or Stage11 resource changed.
PLAN_ARTIFACT: `/tmp/dldws001-ops-plan-20261020/deployment-plan.md`; sanitized evidence: `/tmp/dldws001-ops-plan-20261020/evidence/read-only-preflight.json`.

NEXT_DECISION: Select/approve an independent persistent backup target and decide whether losing the old container ID on Compose recreation is acceptable; only after those blockers are resolved request a separate actual-backup execution.

## SEPARATE APPROVED EXECUTION — Synology NAS backup target read-only verification and future container-ID decision

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval in the DLDWS-001 Synology NAS backup target verification and future container-ID decision request.
EXECUTION_STATUS: BLOCKED; no NAS target could be verified from CT108 and no Proxmox host inspection path was identified.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
WORKSTREAM_STATUS: IN_PROGRESS
EXECUTION_CONTRACT_VERSION: 1.0.0
CANONICAL_BASE: teddy-subtitle-stage11 at c738ef22ec3b888dbde9bcdf07e1caef2dbff7cd.
CONTAINER_ID_CHANGE: APPROVED_FOR_FUTURE_APPROVED_COMPOSE_DEPLOYMENT_ONLY; this is not authorization to replace a container now.

This separate phase records the user's decision that Synology is the preferred future Downloader backup destination and that a later separately approved Compose deployment may replace the existing Downloader container ID. NAS target inspection is a Downloader backup prerequisite; the Discovery Writer Safety copy records the shared task authorization and does not authorize Writer, socket, or systemd changes.

### AUTHORIZED_SCOPE

- After exact canonical approval readback in both workstreams, perform read-only inspection of existing NAS mounts visible in CT108; if none is visible there, read-only inspection of existing NAS mounts on an accessible Proxmox host is allowed.
- Identify an actual Synology mount and existing shared-folder path from mount metadata, including mount path, filesystem type, NAS/export identity, mount options, and permission metadata. Do not assume an arbitrary directory is a NAS share.
- Compare the candidate filesystem/source with /opt/missav-dlp-web/work to establish whether storage is independent.
- Read actual free space and, where exactly supported, free inode count. Require at least 40 GB free and 20,000 free inodes. If exact capacity, inode, persistence, independence, or access metadata is unavailable, report UNKNOWN and do not infer PASS.
- Inspect only existing mount and directory metadata. Do not enumerate or read NAS file contents, create a directory, or perform a write test.
- Record the measured result in both ACTIVE_WORK files and the canonical handoff. Reuse the prior production plan and image evidence; do not repeat completed build or regression work.

### PROHIBITED_SCOPE

- No NAS mount/unmount or share configuration change; no directory creation, file write, backup, restore, or cleanup.
- No Downloader container start, stop, restart, replacement, rename, or removal; no Docker build, image change, or Compose edit.
- No download, retry, recovery, MP4 operation, operational database write, Writer service/socket/systemd change, Stage11, NAS/Jellyfin data change, or modification of protected candidate worktrees.
- The future container-ID decision does not waive the independent-backup, restore-verification, pinned-image, data-preservation, or rollback requirements and does not authorize current deployment.

### ACCEPTANCE_CRITERIA

- Confirm the approval record has matching task ID, status, contract version, and required workstreams in both copies and read it back from the exact canonical commit before NAS inspection.
- Report NAS_ACCESS, BACKUP_TARGET, measured free space and free inodes or UNKNOWN, STORAGE_INDEPENDENCE, one recommended existing-share backup path, and any remaining blockers.
- Preserve all prior DLDWS-001 results and the current production state. Record PRODUCTION_BACKUP=NOT_RUN and PRODUCTION_DEPLOYMENT=NOT_RUN.
- If an eligible share is found, stop after recommending it. Actual backup and restore verification require a separate explicit execution approval.

NEXT_DECISION: Complete the authorized read-only NAS mount and capacity inspection, publish the factual result in both workstream records and the canonical handoff, then stop before any backup or deployment.

### EXECUTION_RESULT — Synology NAS read-only target check (2026-10-20)

NAS_ACCESS: UNKNOWN. No NFS, NFS4, CIFS, or SMB3 mount or remote source was visible in CT108. The current LXC environment exposes no Proxmox management tools, configured SSH host alias, or Proxmox hostname mapping; no remote host connection was attempted.
BACKUP_TARGET: BLOCKED. No existing Synology share or eligible backup directory could be identified. No directory was created and no write test was performed.
FREE_SPACE: UNKNOWN for NAS. For comparison only, /opt/missav-dlp-web/work and /var/backups resolve to the same local /dev/loop4 ext4 filesystem; the latest read-only measurement showed 31,988,432,896 bytes available, below the 40 GB requirement.
FREE_INODES: UNKNOWN for NAS. The same local source filesystem showed 6,128,302 free inodes; this is not a NAS target measurement.
STORAGE_INDEPENDENCE: UNKNOWN. No NAS filesystem was visible to compare with the source; /var/backups is on the same filesystem as the source and is not an eligible destination.
CONTAINER_ID_CHANGE: APPROVED_FOR_FUTURE_DEPLOYMENT only. No container operation was performed.
PRODUCTION_BACKUP: NOT_RUN. PRODUCTION_DEPLOYMENT: NOT_RUN. OPERATIONS: NONE.

NEXT_DECISION: Provide an authorized read-only Proxmox host access path or identify an existing Synology share already visible to CT108; then repeat only the read-only mount, capacity, inode, and independence checks. Any new mount requires separate authorization.

## SEPARATE APPROVED EXECUTION — Proxmox Data_5TB production backup and restore verification

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval in the DLDWS-001 Proxmox 5TB HDD actual backup and restore verification request.
EXECUTION_STATUS: BLOCKED_HOST_ACCESS; no production backup, archive verification, or restore command was run.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
WORKSTREAM_STATUS: IN_PROGRESS
EXECUTION_CONTRACT_VERSION: 1.0.0
CANONICAL_BASE: teddy-subtitle-stage11 at f116284f90aa920f56fbb4abda7d3ab00e00b37b.

The approved execution is limited to creating and verifying a backup of the Downloader work data on the separately attached Proxmox Data_5TB disk, then restoring it into a new temporary validation directory on that disk. The paired Discovery Writer Safety record documents the shared DLDWS-001 authorization only; it does not authorize Writer, socket, or systemd changes.

### USER_PROVIDED_TARGETS — NOT REVERIFIED

- Source: Data_2TB, /dev/nvme1n1p1, /mnt/pve/Data_2TB; CT108 path /opt/missav-dlp-web/work.
- Destination: Data_5TB, /dev/sda1, ext4, /mnt/pve/Data_5TB, under /mnt/pve/Data_5TB/dldws001-backups/.
- The stated approximately 2.9 TB free space and 151,919,155 free inodes are user-provided prior observations, not measurements from this execution.
- The only permitted execution host is the actual Proxmox host pve. Downloader LXC is not a substitute. Do not guess an SSH target or alter/mount storage.

### AUTHORIZED_SCOPE

- Only from a confirmed pve host, perform the read-only preflight for CT108 identity, existing Docker container state, source stability, source and destination mounts/devices, free space/inodes, and backup-stream error propagation.
- If every preflight passes, create one uniquely named root-owned mode-0700 backup run directory without overwriting existing files. Read source data through pct exec 108 or another verified read-only method; write only the approved backup and exact-run verification files under Data_5TB.
- Preserve paths, contents, numeric ownership, permissions, available ACL/xattr and sparse-file metadata, and symlink identity without permitting archive path traversal. Capture pipeline errors, use a partial filename until success, and do not auto-retry or force-clean on failure.
- Compare source state before and after, verify archive SHA-256, and restore the archive only to a new empty scratch directory in the same run area. Verify restored file contents, paths, counts, sizes, ownership/modes, and metadata.
- Keep the verified archive. Remove only a verification directory created by this exact run if safe and needed; never remove any pre-existing file.
- Record the final result in both ACTIVE_WORK files and the canonical handoff. Production restore and deployment remain unauthorized.

### PROHIBITED_SCOPE

- Do not run any backup or storage command from Downloader LXC or an unverified host. If the active host is not pve or access is unavailable, stop with BLOCKED_HOST_ACCESS.
- No production container start, stop, restart, recreation, replacement, image or Compose change; no restore into the operational path.
- No changes to source data, Docker/Compose, Writer/systemd/socket, DB, downloads/retries/MP4, NAS/Jellyfin, Stage11, other VM/LXC, or protected candidates.
- No mount/unmount, LXC shutdown, system service interruption, automatic retry, overwrite, or cleanup outside the exact new verification directory.
- Never publish task/settings contents, URLs, tokens, identifiers, or full source listings to GitHub or logs.

### ACCEPTANCE_CRITERIA

- The identical approval scope is present in both active workstreams and read back from the exact canonical commit before any operation.
- PASS requires a stable source, a verified separate Data_5TB device with at least 40 GB and 20,000 free inodes, complete archive integrity, and a real restore comparison.
- If host identity, source stability, device separation, metadata preservation, streaming errors, archive verification, or restore comparison is unknown or fails, stop without asserting backup readiness.
- Report BACKUP_TARGET, SOURCE_STABILITY, PRODUCTION_BACKUP, ARCHIVE_INTEGRITY, RESTORE_VERIFICATION, DATA_PRESERVATION, and PRODUCTION_DEPLOYMENT separately.

### EXECUTION_RESULT — host access preflight (2026-10-20)

CANONICAL_BASE_CONFIRMED: f116284f90aa920f56fbb4abda7d3ab00e00b37b.
CURRENT_EXECUTION_HOST: hostname downloader; systemd-detect-virt reports lxc; root filesystem is /dev/loop4 ext4. This is not Proxmox host pve.
PVE_ACCESS: NOT_AVAILABLE_IN_CURRENT_CONTEXT. No pct or pvesh command, configured SSH host alias, or Proxmox hostname mapping is present. No remote connection was attempted and no storage path was accessed.
SOURCE_STABILITY: UNKNOWN. The production container status and source write activity were not inspected from this non-pve context.
BACKUP_TARGET: BLOCKED. Data_5TB mount, device, available space, free inodes, and separation from Data_2TB were not verified.
PRODUCTION_BACKUP: NOT_RUN.
ARCHIVE_INTEGRITY: NOT_RUN.
RESTORE_VERIFICATION: NOT_RUN.
DATA_PRESERVATION: UNKNOWN. No operational source or destination data was accessed.
PRODUCTION_DEPLOYMENT: NOT_RUN.
OPERATIONS: NONE. No container, storage, source data, service, or deployment resource was changed.

NEXT_DECISION: Rerun this approved backup-only phase from an authorized shell on the actual Proxmox host pve; first repeat every read-only preflight. Do not resume from Downloader LXC or guess a host route.

## SEPARATE APPROVED EXECUTION — production Compose reproduction and rollback readiness

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval in the DLDWS-001 production Compose reproduction and final rollback readiness request.
EXECUTION_STATUS: COMPLETED_READ_ONLY; configuration reproduction and rollback procedure PASS. Production deployment remains unauthorized.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
EXECUTION_CONTRACT_VERSION: 1.0.0
CANONICAL_BASE: 1cc201361471de85769e008e9faf7c3ad83da010.

### APPROVED_SCOPE_AND_ACCEPTANCE

- After identical canonical approval readback, inspect the actual Downloader LXC container, the three existing Compose files in their original order, interpolation sources, local pinned images, and relevant configuration metadata.
- Resolve Compose using sensitive values only in memory; never print or persist inspect environments, full resolved configuration, credentials, URLs, or secret values. Do not assume the Downloader container contains every interpolation input.
- Validate a final image-only override for new image sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573 and rollback image sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f. Compare all other service/project settings and effective container values.
- Verify a reproducible configuration source and recovery route for the /tmp Compose override. Prepare isolated verification material and exact future deployment/rollback commands targeting only missav-dlp-web with no dependency recreation.
- No container lifecycle command, image/tag/build/pull change, operational Compose/env write, data restore/write, download/retry/MP4 operation, Writer/Gluetun change, NAS/Jellyfin/Stage11 change, or protected-worktree modification is authorized.
- Preserve history. Record results in both ACTIVE_WORK files and the existing handoff. Successful configuration validation does not authorize deployment or establish full application health.

### USER_SUBMITTED_BACKUP_EVIDENCE

DATA_BACKUP: PASS, based solely on the user's submitted Proxmox host execution results, not a Codex host verification.
BACKUP_PATH: /mnt/pve/Data_5TB/dldws001-backups/backup-20261020-110732-TbdQOd.
Reported results: BACKUP_ARCHIVE PASS; ARCHIVE_SAFETY PASS; RESTORE_CONTENT_HASHES 8640/8640; SOURCE_RECHECK PASS; RESTORE_METADATA PASS; CONFIG_BACKUP PASS; CONFIG_RESTORE PASS.
SOURCE_MANIFEST_SHA256: 252491423da01d4f1eeabad3e7caeaeac3e8cb23b2eb46818aba91b7be178d16.
Do not repeat these completed backup/restore tests. Reconfirm source/backup state immediately before any later approved deployment.

NEXT_DECISION: Complete only the read-only Compose/interpolation/image-only override and rollback validation; actual deployment requires separate approval. Ordinary startup can save task state, start retry/MP4 recovery workers, clean temporary files, and refresh proxies; health-only READY does not verify production data or application integration.

### EXECUTION_RESULT — read-only Compose reproduction and rollback readiness (2026-10-20)

CANONICAL_APPROVAL_READBACK: PASS at ed9b8596bfcd03e0f6f60e9a2312fd88674139f1; both approval sections matched.
COMPOSE_REPRODUCTION: PASS. Original project/service and all three Compose inputs match the existing container. All file hashes match the prior audit.
ENV_INTERPOLATION: PASS. The actual recorded interpolation source is --env-file /opt/missav-dlp-web/gluetun.env. It resolves without ambient interpolation values; all 31 service environment values and the full effective old/new-image environment match inspect. No secret values were printed or persisted.
IMAGE_ONLY_OVERRIDE: PASS. Both candidate and rollback full models differ from the original only at services.missav-dlp-web.image; exact local image IDs are present. Ports, 14 mounts, Writer RO socket/GID 988, network/DNS, restart, resource/security and execution defaults match.
OLD_IMAGE_ROLLBACK: READY. Explicit env-file, project, original file order, exact old image override and service-only --no-deps --pull never --no-build argument array are validated, not executed.
DATA_BACKUP: PASS solely from the user's submitted Proxmox execution results; not a Codex host verification. The reported 8640/8640 restore hashes and config restore PASS were reused without repeating backup tests.
ROLLBACK_READINESS: READY for configuration and procedure; source/backup/task/parts/queue state and maintenance conditions must be reconfirmed immediately before any separately approved ordinary start.
TEMP_OVERRIDE_RECOVERY: PASS. Exact non-secret contents and SHA-256 880cfcc3a249898091e5589470f7d4f36d1f0893501a7b5dbf374903575c0a94 are preserved in canonical handoff. Isolated reconstruction matched; no production restore ran.
FINAL_VERIFICATION: PASS, 36 checks. The initial helper result is retained: unordered inspect Mounts and an empty dependency label caused false comparisons. The final helper compares complete sorted mount sets and actual Compose dependency semantics; no product behavior or safety check was relaxed.
PRODUCTION_DEPLOYMENT: NOT_RUN. Container 880cf97a6a3dece8e5ea51def22900c3aa41c32c2b73ba8f098c3025d7e9d4ca remained exited (137). Compose/env inputs, Writer PID/socket metadata and Gluetun ID/PID/start state were unchanged. No work data, database, NAS/Jellyfin or Stage11 resource was accessed or changed.
PLAN: /tmp/dldws001-compose-final-20261020-r1zmpp5n/execution-plan.md; SHA-256 0dc8c5189abcf1a300915ba9756e87d171c74b1fb8623e44765d542a3b0a63be.
FINAL_EVIDENCE: /tmp/dldws001-compose-final-20261020-r1zmpp5n/verification-final.json; SHA-256 a6abebb5d123db6ca464f9105962c17268dbef68e8a4d5fab45e2e9c9148e866.

NEXT_DECISION: User decision on production deployment of exact image sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573 under the recorded backup/rollback and fresh pre-start gates. No execution is authorized by this review result.

## SEPARATE APPROVED EXECUTION — one-time Downloader production deployment and conditional rollback

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit final user approval in the DLDWS-001 one-time Downloader production deployment and safe rollback request.
EXECUTION_STATUS: COMPLETED_PASS; user-approved concurrency=4 preserved and same-container continuation verified.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
EXECUTION_CONTRACT_VERSION: 1.0.0
CANONICAL_BASE: 48d511e0555062c8cc9a737a3cb5d182f209dae3.
ATTEMPT_LIMITS: One candidate deployment; at most one conditional old-image rollback; no automatic retry.
NEW_IMAGE_ID: sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573.
OLD_IMAGE_ID: sha256:da1e46073bb94b1f942b67b2fead20cc00656922b65f446ef7316b48d706aa0f.

### AUTHORIZED_SCOPE_AND_MANDATORY_GATES

- Publish identical approval scope in both workstreams and verify exact canonical readback before operational preflight or change.
- Reuse the verified execution plan (SHA-256 0dc8c5189abcf1a300915ba9756e87d171c74b1fb8623e44765d542a3b0a63be) and evidence (SHA-256 a6abebb5d123db6ca464f9105962c17268dbef68e8a4d5fab45e2e9c9148e866) in /tmp/dldws001-compose-final-20261020-r1zmpp5n.
- Reconfirm backup disk, archive and source-manifest availability on pve immediately before deployment. The existing successful backup/restore evidence is user-submitted, not Codex-executed. If pve is inaccessible, require fresh user read-only evidence; absent or insufficient evidence blocks as BLOCKED_BACKUP_PREFLIGHT.
- Backup run: /mnt/pve/Data_5TB/dldws001-backups/backup-20261020-110732-TbdQOd; source-manifest SHA-256 252491423da01d4f1eeabad3e7caeaeac3e8cb23b2eb46818aba91b7be178d16. Preserve the archive and prior evidence; do not repeat backup or restore.
- Reconfirm correct CT108/Downloader environment, old container ID/image and exited status, no duplicate/source-writing process or conflicting restart automation, Writer/socket and Gluetun stability, and unchanged ports/mounts/network.
- Read-only recheck tasks and fragments. Block ordinary start on running/pending work, error retries below cap, changed/unknown partial files, orphan/loose temporary files, queued MP4 recovery, damaged source or unexplained backup differences.
- Re-render the exact three-file Compose order with --env-file /opt/missav-dlp-web/gluetun.env, project/service missav-dlp-web, then apply only the validated final image override. Confirm all 31 environment values, 14 mounts, port 58000:5000, Writer RO/GID 988, dependency, network/DNS, security/resources and restart settings. Any drift blocks.
- After every gate passes, execute the single validated candidate command targeting only missav-dlp-web with --no-deps --pull never --no-build. Container ID replacement is approved. No image pull/build/tag change or dependency recreation.
- Inspect actual image/config/restarts, HTTP and application job state, fragment preservation, unexpected download/retry/MP4 activity, read-only Writer application integration and startup logs. Distinguish task serialization from semantic damage; health-only/socket READY alone is insufficient.
- On a critical post-start failure, safely stop only the new Downloader to prevent repeated startup. A single old-image override rollback is allowed only when backup access, old image/config, understood compatible state and no conflicting new data are established. Unknown/conflicting changes block as BLOCKED_MANUAL_RECOVERY; never automatically unpack over production data.
- Preserve source data, backup, old image/config and all prior records. Record the final result in both ACTIVE_WORK files and canonical handoff with remote readback.

### PROHIBITED_SCOPE

No download/retry/recovery trigger, forced job resume, real MP4/NAS transfer test, database direct write, fragment/task deletion, backup modification, Writer/systemd/socket change, Gluetun or other container change, NAS/Jellyfin/Stage11 change, protected candidate edit, image build/pull/retag/delete, repeated deployment/rollback or unrelated product/code change.

NEXT_DECISION: Approved execution completed; see FINAL EXECUTION RESULT and FINAL_NEXT_DECISION below. Real download/MP4 tests remain NOT_RUN.

### USER CLARIFICATION — intentional max_concurrent change and continuation

The user teddy explicitly confirmed that they changed max_concurrent from 2 to 4 and requested continuation. Preserve 4; do not restore 2. The application log records one non-loopback PUT /api/settings with HTTP 200 at 2026-10-20 04:49:54 UTC. Reversing only that field in memory with the existing serializer reproduces the exact prior settings SHA-256, proving all other saved settings are unchanged. No production setting was rewritten by Codex.

The single Compose deployment had succeeded and the initial HTTP/job/Writer/source checks passed. A later settings-hash checkpoint caused a safety stop before this clarification. The existing candidate container 0ea7bb918b1b8095dabd93c70729c45bd5bbca7f857c788b4199bff32274ed28 is stopped on the approved new image.

CONTINUATION_SCOPE: Under the user's request to continue with the intentional setting, start this exact already-deployed container once after verifying its unchanged identity/config, source and approved max_concurrent=4. This is a single resume of the same object; do not rerun Compose, recreate the container, change an image, restore settings/data, or trigger downloads. Repeat actual read-only post-start validation. The original conditional single rollback authority remains subject to safe-data and no-conflict checks.
DEPLOYMENT_ATTEMPTS_USED: 1 of 1.
RESUME_LIMIT: One necessary start of the same stopped candidate object; no automatic retry.
ROLLBACK_ATTEMPTS_USED: 0 of 1.

### FINAL EXECUTION RESULT — Downloader production deployment (2026-10-20)

PRE_DEPLOY_GATE: PASS.
BACKUP_RECHECK: PASS from fresh user-submitted pve evidence: HOST, DATA_5TB_MOUNT, BACKUP_ARCHIVE_READABLE, SOURCE_MANIFEST_SHA256 and PVE_BACKUP_RECHECK all PASS. Codex did not access pve or perform the host backup/restore. The prior 8640/8640 restoration and configuration checks were reused, not repeated.
COMPOSE_RECHECK: PASS, including 36 original and immediate pre-deploy comparisons. Only the target image changed; all 31 service environment values, 14 mounts, port 58000:5000, Writer RO mount/GID 988, dependency, network/DNS, restart and security/resource settings matched. No secrets were printed or persisted.
PRODUCTION_DEPLOYMENT: PASS. Exactly one service-only Compose up used --no-deps --pull never --no-build. No build, pull, retag, second deployment or dependency recreation.
RUNNING_IMAGE: sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573.
NEW_CONTAINER: 0ea7bb918b1b8095dabd93c70729c45bd5bbca7f857c788b4199bff32274ed28; running; RestartCount 0. The old exited object 880cf97a6a3dece8e5ea51def22900c3aa41c32c2b73ba8f098c3025d7e9d4ca was replaced as approved. Its exact old image remains local.
CONTINUATION: The initial deployment checks passed, then a settings-hash change caused one precautionary stop. The user teddy confirmed their intentional max_concurrent 2-to-4 change and requested continuation. After identical canonical approval readback at 8db43cd72dca47eb681df9dd76ced4fe59196dbb and all fresh resume gates, the exact same new container was started once at 2026-10-20 04:57:33 UTC. No Compose command, image replacement or data restore was repeated. Same-container resume verification completed PASS at 04:58:10 UTC; final checkpoint PASS at 04:58:37 UTC.
USER_SETTING: max_concurrent=4 preserved. The in-memory reversal of only this field exactly reproduced the old settings bytes/hash, proving no other saved setting changed. Codex did not rewrite settings. Live GET /api/settings confirmed 4, auto_retry=true and auto_retry_max=30. No state-changing HTTP request was observed after the resume.
DOWNLOADER_HTTP: PASS. Host /login and authenticated application / returned HTTP 200; /api/tasks and /api/settings returned HTTP 200; /auth/check returned 204. The read-only maintenance probe used an ephemeral in-memory standard Flask session with existing protected credentials; live authentication guard unchanged, interactive login flow not tested. No app/bootstrap import was executed by the probe.
JOB_STATE_PRESERVED: PASS. All four ENOSPC error tasks and retry counts [30,30,30,30] match persisted/API state. Task bytes and semantic content were unchanged. No pending/running task, retry-eligible error or queued MP4 recovery was present.
FRAGMENTS_PRESERVED: PASS. Four task-linked .parts directories, 8637 files and 16996662891 bytes match full pre-deploy SHA-256 and metadata checks after the resume. This includes 8633 TS fragments and four known filelist.txt metadata files. Ownership/modes, directory metadata and other existing root entries match. No orphan .parts, loose temporary TS, unexpected download/retry/remux process or corresponding activity log was observed. At least 35 seconds of monitoring covered two retry-monitor periods.
WRITER_APP_INTEGRATION: PASS strictly for the installed application UnixSocketDiscoveryWriterClient health path from the deployed container using its actual mount/environment/permissions; protocol_version=1 and status=READY. Downloader HTTP/task functionality was verified separately. Library mutation, discovery catalog workflows and full business integration were not exercised; no preflight_holding or mark_absent request was sent.
RUNTIME_INTEGRITY: PASS; all six final application/bootstrap/entrypoint/MP4/proxy/Writer source hashes match the verified image evidence.
ROLLBACK: NOT_NEEDED; zero rollback attempts. Old image/config/backup references remain preserved. Any later restore must account for the user-approved concurrency=4 rather than blindly overwriting it with the older backup value.
REAL_DOWNLOAD_TEST: NOT_RUN. REAL_MP4_TEST: NOT_RUN. Existing four-error-job recovery and Stage11 subtitle quality are outside this PASS.
OPERATIONAL_CHANGES: Only the Downloader container was recreated once, safely stopped once on the subsequently explained setting change, then the same object resumed once. Existing Compose/env/image files were not edited. Normal startup initialized the empty MP4 queue directory/lock and refreshed the proxy pool; no queue job, fragment loss or task mutation occurred. User teddy's settings write is explicitly preserved. Writer PID/socket metadata, Gluetun ID/PID/start state and all other container identities remained unchanged. Codex issued no DB writes, NAS/Jellyfin actions or Stage11 changes.
REMAINING_WARNING: SpoofDPI startup failed and the successful proxy pool refresh reported failed speed measurement. These existing startup warnings did not prevent HTTP/jobs/Writer health or preservation checks; actual download/network behavior remains unverified. No unapproved fix or network/media test was attempted.
DOCUMENT_VALIDATION_NOTE: The first governance check exposed repeated CONTRACT_VERSION field labels in execution history, including three inherited from earlier canonical phases. Their values all remained 1.0.0. Only those execution annotations were renamed EXECUTION_CONTRACT_VERSION, preserving the single authoritative header, contracts, task IDs, prior evidence and authorization meaning. Validation code and safety assertions were not changed.
EVIDENCE_ROOT: /tmp/dldws001-deploy-gate-20261020-bw5kkspl; restricted local evidence, prior checkpoints/failures retained.
RESUME_RESULT_SHA256: de3a33678055823a451886f80725d6fb9a887db5c16501bd25838c375e25660f (resume-result.json).
FINAL_CHECKPOINT_SHA256: 1afda045ebddb619467d49bbad0728fd50dd98eff2f49d6c9583799142596bab (final-after-user-clarification.json).
FULL_POST_RESUME_SOURCE_EVIDENCE_SHA256: bc81d19498dbf790c24509e833f18d8583bcbc331b8019cd198c2ef98e2e0f36 (resume-source-after.json; filenames represented only by digests).

FINAL_NEXT_DECISION: This approved Downloader production transition phase is complete. A separate read-only investigation of the remaining SpoofDPI startup warning is the next proposed task. No download/recovery/MP4/NAS action is authorized by this result. DLDWS-001 remains registered IN_PROGRESS for separately approved follow-up; Governance remains INACTIVE/NONE and Stage11 S11-WX011 is unchanged.

FINAL_DOCUMENT_CHECKS: PASS; all-workstream structure, shared DLDWS-001 preflight, unchanged S11-WX011 preflight, Governance smoke 21/21 and git diff --check. No router/contract/Stage11/validation-script change.


## SEPARATE APPROVED EXECUTION — read-only SpoofDPI and proxy-speed warning investigation

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval to investigate the two remaining production network warnings, without reproduction or repair.
EXECUTION_STATUS: COMPLETED_READ_ONLY; findings and unresolved causes recorded below.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
EXECUTION_CONTRACT_VERSION: 1.0.0
CANONICAL_BASE: e7323e553c625163c9ff0eb97d7438713a0cde9f.

### AUTHORIZED_SCOPE

- Read existing relevant Docker logs, deployed source/binary metadata and execution configuration, and current process/listener/network metadata. Reuse prior evidence; do not repeat successful deployment or data-preservation tests.
- Trace SpoofDPI startup conditions, actual failure stage, optional/required role and fallback behavior; distinguish evidence from unverified hypotheses.
- Trace successful proxy-list refresh separately from speed measurement, including actual failure handling, selection fallback, and any proven relationship to SpoofDPI. Report UNKNOWN when logs cannot distinguish timeout, DNS, TLS, authentication or other causes.
- Preserve running image sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573 and user-approved max_concurrent=4. Preserve prior production deployment/data/Writer PASS and REAL_DOWNLOAD_TEST=NOT_RUN.
- Writer Safety participates only for shared-task authorization consistency; Writer itself is outside this investigation.
- Record sanitized findings identically in both ACTIVE_WORK files and existing canonical handoff, with exact remote readback. Suggest at most one smallest scoped follow-up; apply no fix.

### PROHIBITED_SCOPE

No lifecycle/Compose command, SpoofDPI execution/restart, proxy speed rerun, new external connection test, settings/environment/source edit, image build/pull/replace, actual download/retry/MP4 action, download/DB write, Writer/Gluetun/NAS/Jellyfin/Stage11 change, or protected candidate edit. Do not expose proxy endpoints, credentials, URLs, cookies or tokens. Only these approved records/handoff and isolated sanitized evidence may be written.

### ACCEPTANCE_AND_NEXT_DECISION

Identify exact log/code/config locations and bounded impact for both warnings. Report root cause CONFIRMED/LIKELY/UNKNOWN, relationship CONFIRMED/NOT_ESTABLISHED and download impact BLOCKING/DEGRADED/NO_IMPACT_CONFIRMED/UNKNOWN; preserve uncertainty without an active reproduction. Finish after read-only findings; repairs and real-use tests require separate user approval.

### EXECUTION_RESULT — read-only network warning investigation (2026-10-20)

SPOOFDPI_ROOT_CAUSE: UNKNOWN. The failure stage is confirmed, but the reason for process termination cannot be recovered from the retained output.
PROXY_SPEED_ROOT_CAUSE: CONFIRMED for the warning/selection condition; the underlying individual bandwidth-request exception category remains UNKNOWN.
ERROR_RELATION: NOT_ESTABLISHED.
DOWNLOAD_IMPACT: UNKNOWN for real downloads; static fallback and remaining working proxy inventory do not prove real-use success or a global download block.
PRODUCTION_CONTAINER: UNCHANGED.
DATA_PRESERVATION: NO_WRITES_BY_INVESTIGATION.
PRODUCTION_DEPLOYMENT: NO_NEW_DEPLOYMENT.
REAL_DOWNLOAD_TEST: NOT_RUN.

#### SpoofDPI evidence and bounded impact

- Existing Docker logs contain [System] SpoofDPI 가동 실패 at 2026-10-20T04:46:52.959857000Z and 04:57:35.770829000Z. The deployed app.py:124-142 spawns exactly [spoofdpi], waits two seconds and emits that message only when poll() is not None. This proves child termination by the poll, not a binary-not-found branch. The actual return code, termination signal and child diagnostic are UNKNOWN.
- Binary /usr/local/bin/spoofdpi exists, executable mode 0755, uid/gid 501:50, ELF linux/amd64, SHA-256 73336b61fb2c4439352a19b2e397e956d3318a098cbc339207b5441198de93d0. Static Go build metadata reports github.com/xvzc/spoofdpi v1.5.5+dirty, revision 0b49eafe80fca3636fdf58a338b405f663c9c37d. The binary was read, never executed. The application process UID/GID is 0:0; no current SpoofDPI process or TCP 8080 listener exists. Current port state cannot establish whether there was a startup-time collision. No argument, config, port, network, Docker permission or version incompatibility is proven.
- app.py:128-137 redirects stdout to PIPE and stderr to that same pipe, but never reads/forwards the pipe or records the return code. The deployed teddy_logging capture does not intercept subprocess pipes. Thus the existing generic message cannot identify DNS/TLS/listen/config/permission failure; no reproduction was attempted.
- SpoofDPI is the optional local HTTP proxy leg for custom MissAV HTML extraction, expected on loopback port 8080. Normal startup attempts it regardless of spoofdpi_enabled; health-only suppresses the spawn. The setting controls the extraction proxy preference. app.py:241-258 tries local proxy then None with per-request error handling. Actual deployed teddy_entrypoint.py:389-403 uses that custom extractor. teddy_bootstrap.py wraps task requests with teddy_routing.request_route; teddy_routing.py:40-44 overrides explicit request proxies for selected public-proxy/VPN routes. Generic downloads and proxy-pool initialization do not require the SpoofDPI process. The missing local leg may reduce reachability for sites requiring it, but actual download impact is untested.

#### Proxy measurement evidence and bounded impact

- The two retained refresh-completion logs report 48 candidates -> 12 healthy at 04:47:23 UTC and 48 -> 7 healthy at 04:58:08 UTC, both with the speed warning. They are completion, not pool-initialization-failure logs. A single read-only local GET /api/proxy/status (existing snapshot-only handler) confirmed enabled=true, ready=true, refreshing=false, candidate_count=48, healthy_count=7, speed_tested_count=4, selected current_speed_bps=0 and current_learned_speed_bps=0. last_error is empty; all three feed sources report no error. No endpoint, exit IP, credential or raw error text was retained.
- Therefore four retained proxies have successful bandwidth measurements: this is not total speed-test failure or a failed proxy pool. teddy_proxy_pool.py:375-383 decides the warning only from healthy[0].speed_bps, ignoring the successful measurements of other rows. snapshot():624 counts all positive measurements, explaining the apparent disagreement between the log and live state.
- _measure_bandwidth():251-281 requires HTTP 200 and at least 256 KiB of the requested 512 KiB within timeout=10; it otherwise leaves speed_bps=0 and stores a truncated bandwidth_error on the in-memory row. Possible failures include HTTP status, short body and request exceptions, but no existing evidence identifies which of timeout/connect/DNS/TLS/auth/proxy-format categories occurred for the selected row. snapshot() does not expose bandwidth_error, refresh logs omit it, and _save():107-116 does not persist measurement rows. No measurement was rerun or process memory probed.
- _rank_by_real_speed():318-338 intentionally keeps HTTPS-verified candidates even when benchmarking fails. _selection_key():303-315 substitutes max(1,1000000-latency_ms) when measured/learned speed is unavailable, then applies failure/success weights. It does not prioritize successful measurement as a separate tier. An unmeasured/failed row can therefore precede measured rows, as the current selected zero-speed row and four other positive measurements demonstrate. The log reports the selected row rather than aggregate measurement success.
- ensure_ready():428-448 and current_proxy():546-555 use enabled/healthy inventory, not a positive speed requirement. A benchmark failure does not by itself disable the proxy download path. Actual site accessibility, throughput and correct best-proxy choice remain unverified; ranking behavior was not modified.
- _check_proxy and _measure_bandwidth pass each candidate proxy explicitly, in independent worker threads without a SpoofDPI route context. SpoofDPI uses its separate child/local-listener path. No direct code or retained runtime evidence establishes a common failure cause; shared environmental causes cannot be ruled out.

#### Preservation, next decision and evidence

- Container 0ea7bb918b1b8095dabd93c70729c45bd5bbca7f857c788b4199bff32274ed28 remains running on sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573, same PID/start timestamp and RestartCount 0. User setting max_concurrent=4 was observed and not changed. Prior deployment, HTTP, job/fragment preservation and Writer-client health PASS remain historical results, not repeated tests in this investigation.
- No lifecycle, SpoofDPI execution, proxy refresh/measurement, external network test, production data/DB write, Writer/Gluetun/NAS/Jellyfin/Stage11 change, or protected-worktree edit occurred. The one local snapshot GET caused no refresh and used an ephemeral in-memory standard Flask session; no app/bootstrap import or secret persistence. Production state/task/parts preservation tests were not rerun.
- ONE_MINIMAL_FOLLOWUP_PROPOSAL: With separate approval, add only the child's return code and bounded, redacted child-output diagnostics to app.py:start_spoofdpi(), so the actual early-exit cause can be identified. Keep startup arguments, routing, proxy selection and normal behavior unchanged. This is a proposal only; no patch, deployment, restart or real-use test is authorized or performed here.
- EVIDENCE_ROOT: /tmp/dldws001-network-warning-audit-20261020-a2i6tx4f (0700; files 0600). findings.json SHA-256: 8b8e0d3a0c2f9916e0b591a024b668c43efa720e70e6a63f845a6a4a23ad4cc1.
- Deployed source SHA-256: app.py 5912b09955493ce74919eb0e017f9e09a842e88ef30c778c9bfeee7b73676287; teddy_proxy_pool.py 9076e7b1ffd94f7868ea3b80aaa3c226233978d8566b7bcc70f7b4c2afcdf41e; teddy_routing.py e1c0c63b4ac360d927873adc5fd5ea6ac4b23743eef4fb55c9d20802932f2254; teddy_bootstrap.py 0bddf29291379fa01b529429303460f85e7c863887d856e99502d5e2e3ae87d4; teddy_entrypoint.py a538f2087ff6466d60ee750551605087932d041ae1667f11951875fb02022916. Sources came from the running container filesystem without import, not assumed from canonical product code.

NEXT_WARNING_DECISION: Read-only investigation complete. The only proposed next action is the separately approved minimal SpoofDPI diagnostic change above; no remediation or real-use test follows automatically.


## SEPARATE APPROVED EXECUTION — isolated Downloader restart/bulk retry UI and SpoofDPI diagnostics

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval for implementation and isolated tests of the three features listed below.
EXECUTION_STATUS: AUTHORIZED_ISOLATED_IMPLEMENTATION; no production connection or deployment authorized.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
EXECUTION_CONTRACT_VERSION: 1.0.0
CANONICAL_BASE: 3a4eed998f99d55433c40b27f1f4715d182e4825.

### AUTHORIZED_SCOPE

- Add a settings-screen button to restart only the Downloader container after explicit confirmation and only when the app can prove no queued/running/paused-transition/MP4 work exists. Require authenticated CSRF-protected requests, fixed target identity, one in-flight operation, and verification of a real post-restart application response before the UI reports success. Reuse existing constrained helper patterns where applicable.
- If no least-privilege controller already exists, implement and test only an isolated host-side control-helper candidate with a fixed Downloader target/protocol. The web app must not receive the Docker socket or arbitrary command/target API. Do not install, grant privileges to, or connect an operational helper. Mark production restart integration BLOCKED_PENDING_APPROVAL until separately approved host wiring exists.
- Add a download-list button and server bulk-retry operation that rechecks current state, includes only failed tasks, avoids duplicate/auto-retry queue races, preserves the existing manual-retry retry-budget reset semantics and all .parts/resume data, reports per-item success/skipped/failure, and fails closed when state or available bytes/inodes are insufficient. Keep max_concurrent=4. Use only synthetic files/tasks in tests; never enqueue or trigger an actual download.
- Add bounded, redacted SpoofDPI early-exit diagnostics in app.py without changing its command arguments, routing, automatic restart behavior, or network behavior.
- Update both source UI and the existing build-time UI patch path so the buttons survive Dockerfile patch ordering. Preserve the existing authenticated UI, individual retry, and settings-save behavior.
- Run focused isolated unit/smoke checks and diff validation. Keep all product changes on an isolated candidate branch and do not push product code or build/deploy Docker images.
- Publish this same authorization and final evidence in both workstreams and canonical handoff. Discovery Writer Safety participates for shared-task authorization only; no Writer code/resource is in scope.

### PROHIBITED_SCOPE

No production Docker or other service lifecycle operation, helper installation/privilege grant, Compose/systemd/host setting change, real download/retry/MP4 task, proxy measurement or external test request, DB/production work-file change, Writer/Gluetun/Selkies/NAS/Jellyfin/Stage11 change, verified image build/deployment, or product-code push to canonical. Do not alter max_concurrent=4 or the existing four failed tasks and 8,637 fragments. Do not implement broader proxy routing or automatic SpoofDPI recovery.

### ACCEPTANCE_AND_NEXT_DECISION

Focused tests cover restart authentication/CSRF/fixed target/activity gates/single-flight/readiness semantics; bulk state eligibility/duplicates/auto-retry race/ENOSPC/partial outcomes/fragment preservation/individual retry regression; SpoofDPI normal/early exit/missing executable/redaction/output bounds; and final patched UI presence/responsive behavior. Any unavailable browser or operational integration evidence stays UNKNOWN/BLOCKED rather than being inferred. Report implementation and test results separately from operational availability. A separately approved host-helper integration and production deployment are future decisions.


## SEPARATE APPROVED EXECUTION — Downloader restart helper installation and safe connection

APPROVAL_DATE: 2026-10-20
AUTHORIZATION: Explicit user approval in the DLDWS-001 Downloader restart helper installation request.
EXECUTION_STATUS: AUTHORIZED; operational preflight pending; no helper files or services installed.
SHARED_TASK: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety
EXECUTION_CONTRACT_VERSION: 1.0.0
CANONICAL_BASE: 37cb16030930f7fe7edd7c8fa9423b4e0f90e9dc.

### AUTHORIZED_SCOPE

- Reuse the existing isolated helper candidate at /tmp/dldws001-ui-convenience-20261020 without changing its dirty worktree; verify the exact execution environment and Docker-engine boundary before any installation.
- Install only a Downloader-specific helper and minimum required settings on the verified Downloader Docker-engine host, and connect only a restricted local client path if this can be done without recreating or changing the production Downloader container.
- Enforce a fixed missav-dlp-web target, authenticated/restricted local communication, no arbitrary command or target input, no Docker socket exposure to the web application, and read-only identity/status checks.
- Validate synthetic requests and use a mock backend for any restart-shaped test. Never invoke a real Docker restart.
- Reassess active, queued, pause-transition, MP4/recovery, and auto-retry state at the execution boundary. If the existing guard cannot guarantee no work starts between the app check and helper execution, keep the restart operation unavailable and report BLOCKED_SAFETY_GAP.
- Record sanitized results in both affected ACTIVE_WORK files and the canonical handoff, then verify exact remote readback. Discovery Writer Safety participates for shared-task consistency; no Writer resource is in scope.

### PROHIBITED_SCOPE

No docker restart, compose lifecycle command, production container stop/start/recreate/replace, image build/pull/deployment, real download/retry/MP4 work, task or fragment change, Writer/Gluetun/Selkies/NAS/Jellyfin/Stage11 change, Docker socket exposure to the web app, or product-code publication. If connection requires changing Compose, image, mount, or the existing container, stop without making that change. If installation fails, only resources created by this execution may be disabled or removed.

### ACCEPTANCE_AND_NEXT_DECISION

- Confirm the target is the Downloader LXC/host with the Docker engine; do not infer CT identity or install on the Proxmox host.
- Verify helper ownership, permissions, fixed target, caller restriction, duplicate/replay behavior, read-only status, client connectivity, and mock-backend behavior without changing the production container.
- Do not leave a real restart interface enabled unless the no-work condition is guaranteed through the actual execution point. Otherwise report RESTART_RACE_SAFETY=BLOCKED and keep restart unavailable.
- Report installation/connectivity separately from production UI deployment and real restart; the latter remain NOT_RUN/NOT_DEPLOYED.


### EXECUTION_RESULT — Downloader restart helper preflight (2026-10-20)

HELPER_INSTALL: BLOCKED. No helper file, service, socket, or production setting was installed or changed.
HELPER_AUTH: FAIL for production readiness. The candidate checks only SO_PEERCRED uid==0 with a root:root 0600 socket; it does not bind callers to the Downloader container identity. Its duplicate/replay registry is in-memory and is reset on helper restart/eviction. The synthetic non-root rejection passed, but operational peer mapping and caller isolation were not verified.
FIXED_TARGET_CONTROL: PASS for isolated mock only. The protocol rejects an extra target field, hard-codes missav-dlp-web, checks the Compose service label, and the mock asserted the exact inspect/restart argv. It does not pin the expected container ID or image; no operational container identity was read.
RESTART_RACE_SAFETY: BLOCKED. The UI route candidate performs its no-work check under queue_admission_lock and sets downloader_restart_pending, and supported queue admission paths check that flag. However, the host helper itself has no one-time app-issued permit/state recheck and accepts a restart from any peer that passes uid==0; execution-time safety and the deployed path were not established. Do not enable the restart operation.
HELPER_CLIENT_CONNECTIVITY: BLOCKED. Runtime was hostname downloader and virtualization type LXC, but CT108 identity was not independently confirmed. /usr/bin/docker exists; Docker API access returned permission denied even as uid 0, so read-only inspect of missav-dlp-web and its mounts could not run. systemctl could not access the system bus. Static systemd verification was blocked by “SO_PASSCRED failed: Operation not permitted”.
REAL_RESTART: NOT_RUN.
RESTART_UI_PRODUCTION: NOT_DEPLOYED.
BULK_RETRY_PRODUCTION: NOT_DEPLOYED.
PRODUCTION_CONTAINER: UNCHANGED; no lifecycle command succeeded or was issued.
PRODUCTION_DEPLOYMENT: NOT_RUN.

CANONICAL_APPROVAL_READBACK: PASS at 26b35a4ef48d283a37343617921dff8e079b3f72; the approval entry is identical in both workstreams. The local checkout is branch codex-stage11-wx001-20261014 at 761fcdce563b32edfa31f5f44f09eb11535e9d8f, not the canonical branch; GitHub connector readback was used for canonical state.
CANDIDATE: /tmp/dldws001-ui-convenience-20261020, branch codex/dldws001-ui-convenience-20261020, HEAD 37cb16030930f7fe7edd7c8fa9423b4e0f90e9dc. Its dirty changes were preserved. Helper SHA-256 a2699e7dd512f73d44c9fa49a8ca7014a2cf277a593cc5a1059ce63135c54776; smoke SHA-256 0c33cfcf4eb8f415bef2c98e0bc8cbdb3ef3c205c3616b3570bff720084b25e7; socket unit SHA-256 055520d6b49c0db7b8506833cbed3d7e43cf39eb01c084eff1474f84096b162b; service unit SHA-256 f8131bed81acff2257179bafef495e64bb84fd07686ee32c411258a222b5cf67.
VALIDATION: Existing candidate mock-backend control smoke passed; it did not contact Docker or a socket. No production status/data, Writer, Gluetun, download, image, Compose, or Stage11 resource was changed. Remote outcome record readback follows in this execution.
NEXT: Close the helper caller-identity/replay and execution-time permit gaps, then repeat preflight from a verified CT108 session with Docker/systemd access. Do not enable a live restart endpoint before both gates pass.

## SEPARATE APPROVED EXECUTION — Downloader server restart excluded (2026-10-20)

USER DECISION: Exclude the new Downloader server restart feature from this isolated candidate. This scope reduction supersedes the prior helper-install approval. Preserve the earlier approval and blocked helper preflight as historical records; do not infer helper installation or restart authorization from them.

SERVER_RESTART_FEATURE=EXCLUDED
HELPER_INSTALL=NOT_RUN
BULK_RETRY=PASS
FLASK_ROUTE_INTEGRATION=PASS
ENOSPC_INODE_BLOCKS=PASS
PARTS_PRESERVATION=PASS
SPOOFDPI_DIAGNOSTIC=PASS
UI_BROWSER=PASS
DESKTOP_LAYOUT=PASS (1440x900)
MOBILE_LAYOUT=PASS (390x844)
SELKIES_SETTINGS_INDIVIDUAL_RETRY=PASS
FINAL_DOCKERFILE_UI_PATCH=PASS
DOWNLOADER_RESTART_CODE_REMAINS=NO
PRODUCTION_DEPLOYMENT=NOT_RUN
REAL_DOWNLOAD_TEST=NOT_RUN
OPERATING_RESOURCES_CHANGED=NONE

The candidate at `/tmp/dldws001-ui-convenience-20261020`, branch `codex/dldws001-ui-convenience-20261020`, HEAD `37cb16030930f7fe7edd7c8fa9423b4e0f90e9dc`, was edited in place without reset, clean, rebase, or commit. Removed the Downloader-only settings button/client handler/API routes, restart-pending flag and its queue gates, helper transport code, helper smoke cases, Docker helper units/service/socket, helper-only ignore entry, and restart-only styling/build markers. The shared `queue_admission_lock` remains around download admission, automatic retry, manual retry, and bulk retry; existing Selkies restart controls remain. The settings copy still says changes require a restart.

Focused validation used an isolated synthetic filesystem/app and no production jobs. The actual Flask test_client covered bulk-route auth/CSRF, failed-only selection, already-queued and MP4 exclusions, duplicate protection against the automatic retry lock race, byte/inode fail-closed behavior, partial results, retry state, and synthetic fragment hashes. Synthetic admin smoke retained SpoofDPI early-exit diagnostics and bulk retry checks. The Dockerfile UI patch was replayed in `/tmp/dldws001-ui-restart-excluded-20261020`; the resulting UI retained the bulk button, Selkies controls and settings guidance, and had no Downloader restart button or request handler. Node.js v24.22.0 and Chromium 156.0.8078.4 ran 10 synthetic browser scenarios. Unexpected console errors: 0; external/production requests: 0. Browser result: `/tmp/dldws001-ui-restart-excluded-20261020/evidence/browser-results.json`, SHA-256 `8241077e96b880a29e425a7fb6a22283d5cbb9ce65c788d724d48bf2d1ea0fa6`. Python syntax and `git diff --check` passed.

Helper installation, live restart, Docker build/deploy, production download/retry, and canonical product-code merge were not run. The existing 4 production error jobs, 8,637 fragments, `max_concurrent=4`, Writer/Gluetun, NAS/Jellyfin and Stage11 remain outside this execution and unchanged.

NEXT: Decide separately whether to authorize canonical publication of the remaining bulk-retry and SpoofDPI candidate changes; no helper installation or production deployment follows automatically.


## SEPARATE APPROVED EXECUTION — Publish bulk retry and SpoofDPI (2026-10-20)

USER_APPROVAL: The user explicitly approved publishing only the verified failed-download bulk retry UI/API and SpoofDPI early-exit diagnostics to the canonical branch. This approval supersedes the earlier prohibition on canonical product-code publication for these two functions only.
CANONICAL_BASE: fd22b55e4ec2fd1bd4846c852d7b3577e97b2544
CANDIDATE: /tmp/dldws001-ui-convenience-20261020, branch codex/dldws001-ui-convenience-20261020, HEAD 37cb16030930f7fe7edd7c8fa9423b4e0f90e9dc.
TASK: DLDWS-001; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.
APPROVED_SCOPE:
- Publish the failed-download bulk retry UI/API, shared queue-admission locking and duplicate prevention, ENOSPC/inode fail-closed checks, and synthetic fragment preservation checks.
- Publish bounded, redacted SpoofDPI early-exit diagnostics without changing its launch arguments or network route.
- Include only the necessary Dockerfile/UI patch integration and focused tests.
- Preserve existing Selkies restart behavior, individual download retry behavior, settings save behavior, and max_concurrent=4.
PROHIBITED: Do not publish any Downloader server-restart UI/API, Docker restart helper, service/socket, privilege or management control path. Do not build/deploy images, restart or replace production containers, run downloads/retries, or change Writer, Gluetun, Stage11, NAS/Jellyfin, or operational data.
VALIDATION: Reuse the recorded Flask route integration and Chromium 10-scenario evidence; run focused syntax, bulk retry/SpoofDPI smoke, final UI patch validation, and git diff --check for the exact selected publication set.
EXECUTION_STATUS: AUTHORIZED; canonical code publication pending approval-record readback and focused prepublication validation.


## SEPARATE APPROVED EXECUTION RESULT — Canonical publication (2026-10-20)

USER_APPROVAL: The user explicitly approved publishing only the verified failed-download bulk retry UI/API and bounded SpoofDPI early-exit diagnostics.
CANONICAL_CODE_PUBLISH=PASS
CODE_COMMIT=453011a0f9c71ccf7a4ab6cfef96b375213211a1
BULK_RETRY=PASS
SPOOFDPI_DIAGNOSTIC=PASS
SERVER_RESTART_FEATURE=EXCLUDED
CANONICAL_READBACK=PASS (12/12 published product/build/test files read back with matching Git blob hashes)
PRODUCTION_DEPLOYMENT=NOT_RUN
REAL_DOWNLOAD_TEST=NOT_RUN
OPERATING_RESOURCE_CHANGES=NONE

PUBLISHED_FILES:
- Dockerfile
- app.py
- teddy_entrypoint.py
- teddy_patch_index.py
- teddy_routing.py
- teddy_downloader_admin.py
- teddy_patch_downloader_admin.py
- teddy_downloader_admin_smoke.py
- teddy_downloader_admin_flask_smoke.py
- teddy_spoofdpi.py
- templates/index.html
- templates/teddy-reliability.js

VALIDATION: Reused the recorded Flask route integration and 10-scenario Chromium evidence. Focused synthetic bulk-retry/SpoofDPI smoke, Python syntax, JavaScript syntax (Node.js v24.22.0), ordered Dockerfile UI patch-chain validation, and git diff --check passed. No Docker image was built; no production container, download, queue, or operational data was changed. Existing Selkies restart and individual-download retry remain; max_concurrent=4 is preserved.
NEXT: Any Docker image build or production deployment requires a separate user approval.


## SEPARATE APPROVED EXECUTION — Final Docker image build and Downloader deployment (2026-10-20)

USER_APPROVAL: The user explicitly approved building a new Docker image from canonical source, replacing only the existing Downloader container, validating HTTP/UI/data preservation, and one safe rollback if required.
CANONICAL_BASE: b3494130fcf504bf468113dede75e86b17655b98
PRODUCT_COMMIT: 453011a0f9c71ccf7a4ab6cfef96b375213211a1
TASK: DLDWS-001; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.
APPROVED_SCOPE: Build and inspect the verified bulk-retry/SpoofDPI candidate from a clean canonical worktree; if all required preflight checks pass, deploy that exact image to Downloader service `missav-dlp-web` only; verify runtime/UI/data and roll back once if material failure requires it.
PROHIBITED: Downloader server-restart UI/API/helper; bulk-retry execution or real downloads; modifying existing jobs/fragments/settings; changing Writer, Gluetun, Selkies, NAS/Jellyfin or Stage11; replacing any service other than Downloader; altering or deleting the existing backup.
PRECONDITIONS: Confirm CT108 identity and Docker engine access; verify the pinned prior/new image, actual Compose inputs and secrets without disclosure, backup archive/readback, current task/fragment hashes and storage capacity; no in-flight download/retry/MP4 work; compose delta is image-only; build output excludes Downloader server restart control. Stop without operational mutation if any check is unknown or fails.
EXECUTION_STATUS=AUTHORIZED; approval-record readback required before build/deploy. Deployment is allowed only after all preconditions PASS.


## SEPARATE APPROVED EXECUTION RESULT — Final Docker image deployment (2026-10-20)

USER_APPROVAL: The user explicitly approved one canonical Docker image build, replacement of the Downloader container only, operational HTTP/UI/data checks, and one safe rollback if required.
APPROVAL_RECORD=PASS; APPROVAL_COMMIT=d307ddac86c94f1741d72f5afb07893ea94c1690; APPROVED_SOURCE_PRODUCT_COMMIT=453011a0f9c71ccf7a4ab6cfef96b375213211a1.
PRE_DEPLOY_GATE=FAIL
BLOCK_REASON: The available shell reports hostname `downloader` and LXC virtualization, but its cgroup does not establish CT108 identity. The default Docker daemon endpoint is `unix:///var/run/docker.sock` and read-only `docker info`/inspect requests returned permission denied. The execution environment therefore cannot confirm or query the authorized CT108 Docker engine.
IMAGE_BUILD=NOT_RUN
IMAGE_VERIFICATION=NOT_RUN
PRODUCTION_DEPLOYMENT=NOT_RUN
BACKUP_RECHECK=NOT_RUN
DOWNLOADER_HTTP=NOT_RUN
BULK_RETRY_UI=NOT_RUN
SPOOFDPI_DIAGNOSTIC=NOT_RUN
SERVER_RESTART_FEATURE=EXCLUDED
JOB_STATE_PRESERVED=UNKNOWN
FRAGMENTS_PRESERVED=UNKNOWN
MAX_CONCURRENT=UNKNOWN
WRITER_INTEGRATION=NOT_RUN
GLUETUN_PRESERVED=UNKNOWN
REAL_DOWNLOAD_TEST=NOT_RUN
ROLLBACK=NOT_NEEDED (no deployment attempt)
OLD_IMAGE_ID=NOT_VERIFIED; NEW_IMAGE_ID=NOT_BUILT; DEPLOYED_SOURCE_SHA=NONE.
OPERATIONAL_RESOURCES_CHANGED=NONE_BY_THIS_EXECUTION.

No Docker permission workaround, privilege escalation, service/configuration change, backup access, build, or deployment was attempted after the access denial. The production state and backup were not re-inspected because the required Docker API/CT108 preflight could not be completed. The deployment remains blocked until an authorized execution session can verify CT108 and access its Docker API without changing or bypassing permissions.
NEXT: Resume the approved preflight from a verified CT108 session with its existing authorized Docker access; rerun the full read-only gates before any build or deployment.


## SEPARATE APPROVED EXECUTION — Writer smoke inode reuse validation (2026-10-21)

> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
USER_APPROVAL: Isolated modification and offline verification of teddy_library_discovery_writer_smoke.py only, based on c4c00605af6ea7ae9109a99ae39e8ecf76fd5c30. Replace inode-inequality assumptions with real socket type/mode, shutdown/cleanup, health, DB/replay and active-listener preservation evidence. Exercise replacement races, including reused/colliding identities, without weakening or skipping safety assertions. Preserve all prior evidence and protected candidates.
BOUNDARY: Use a new isolated working tree, temporary synthetic sockets and databases, preferably Python 3.10. No production Writer code edits, canonical test-code publication, Docker build/deployment, service restart, operational socket/DB/data changes, Stage11 or NAS/Jellyfin work. Record any actual unsafe unlink as FAIL/BLOCKED; do not manufacture a pass.
EXECUTION_STATUS: AUTHORIZED; implementation starts only after matching approval records are remotely read back.


## SEPARATE APPROVED EXECUTION RESULT — Writer smoke inode reuse validation (2026-10-21)

> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
WRITER_SMOKE_ROOT_CAUSE=CONFIRMED
INODE_REUSE_ASSUMPTION=REMOVED
ACTIVE_LISTENER_SAFETY=FAIL
REPLACEMENT_RACE_SAFETY=FAIL
STALE_SOCKET_RECOVERY=PASS
WRITER_SMOKE=FAIL
EXISTING_REGRESSIONS_BEFORE_COLLISION=PASS
UNCHANGED_ACTIVE_LISTENER_GUARD=PASS
UNSAFE_UNLINK_MUTATION_DETECTION=PASS
PYTHON_SYNTAX=PASS
GIT_DIFF_CHECK=PASS
BUILD_FILESYSTEM_REPRODUCTION=INCOMPLETE
PRODUCTION_WRITER_CODE=UNCHANGED
DOCKER_IMAGE_BUILD=NOT_RUN
PRODUCTION_DEPLOYMENT=NOT_RUN
TEST_CODE_CANONICAL_PUBLICATION=NOT_RUN
OPERATIONAL_RESOURCE_CHANGES=NONE

CANDIDATE: /tmp/dldws001-writer-smoke-20261021, branch codex/dldws001-writer-smoke-20261021, base c4c00605af6ea7ae9109a99ae39e8ecf76fd5c30. Only teddy_library_discovery_writer_smoke.py is modified and uncommitted. Existing release worktree remains clean; protected candidates were not edited.

ROOT CAUSE: The supplied CT108 build log fails at original line 243's inode-inequality assertion after the old pathname was removed and a new server bound. A new socket generation need not have a different identity tuple. The restart and stale-recovery checks now verify closed old FD/thread, cleanup and parent boundaries, real socket type/0660/UID/GID/listening FD/health, and the existing DB snapshot/ALREADY_RECONCILED checks. The race inequality was replaced with actual replacement bind/listen/READY, unchanged path/parent/metadata, post-cleanup health, no cleanup unlink and required fail-closed response.

SAFETY FAILURE: Python 3.10.22 executed all existing protocol, DB/replay, restart, stale recovery, active-listener, wrong-type/symlink, ownership, probe-error, distinct replacement and parent-directory race assertions successfully. The added mandatory identity-collision race then FAILS: the replacement was listening and health READY before cleanup, but unchanged canonical _prepare_socket_parent performed one actual dir_fd-based unlink and removed the active listener's pathname while its FD was still listening. Only the identity-key function was aliased to model reuse; bind/listen/health, stat type/owner and unlink were real. A separate unsafe-unlink mutant that even returned WRITER_UNAVAILABLE was also detected. This full smoke failure is preserved; production code was not edited or mocked into a pass.

ENVIRONMENT: The local baseline passed on tmpfs with Python 3.10.22; 32 physical unlink/rebind observations produced 0 equal identities. Docker's filesystem condition was not reproduced, and no Docker rebuild ran. The colliding-key case is deterministic synthetic evidence of the implementation defect, not a claim of locally observed physical inode reuse. The initial sandbox bind denial was recorded separately; socket-enabled isolated tests used temporary paths and synthetic DBs only. No production Writer safety conclusion is inferred for its separately deployed implementation.

EVIDENCE: /tmp/dldws001-writer-smoke-evidence-20261021-8u4jd832/validation-summary.json (SHA-256 6ce9c4d503231c5fef864077da0b6cb83260a6ad76bb0d69d663fceb963b77f2); modified-python310-full.log (b8e69a40ca8e3e1407e7093cda88d68605b3e9a50368ba23ebc13592329686df); collision-mutation-controls.json (8becbb282dd6845b20ddbbb9fc0b3e23a0dc3a69c27fde244759f0697d662a84); comparison.md and writer-smoke.patch. Candidate smoke SHA-256: d1a20a2ad8435499914d5faf238a8f9da5a693b27c0304f40b22d92f854d34b4. Unchanged Writer source SHA-256: 8898087c4830a6e2729c5593377224a9cfa518147aa0ec40bdc554cba392410e. Supplied build log SHA-256: 525ea73e7df2f9f617a767cfffb92b8f9622edf85347dc3648b1868f12057b7a.

NEXT: Obtain separate scope approval to fix or replace the canonical direct socket cleanup path so it refuses active replacement cleanup even when identity keys collide. Do not build/deploy or publish this failing test candidate automatically.


## SEPARATE APPROVED EXECUTION — Active socket replacement race fix (2026-10-21)

> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
USER_APPROVAL: Implement and verify an isolated fix for active-listener unlink caused by stale-check/path-replacement races and colliding socket identities. Use a new working tree based on 6d02dbcc22367cd184017a6e0b5d451f0cd3e9d1; preserve the failed smoke candidate/evidence and all existing protected candidates.
APPROVED_SCOPE: teddy_library_discovery_writer.py and teddy_library_discovery_writer_smoke.py, plus a narrowly scoped Writer-only synthetic safety test if necessary. Transplant the mandatory prior replacement/collision checks without weakening them. Validate actual listener/path/health preservation, no unlink, last-check races, parent/type/owner/probe boundaries, Python 3.10 multiprocess contention and DB replay.
SAFETY_BOUNDARY: Neither extra stat/connect checks nor advisory locks prove protection against a noncooperating replacement. If safe automatic stale cleanup cannot be proved, fail closed and report the stale-recovery/design conflict as BLOCKED; retain the recovery test failure instead of redefining it as PASS. Reuse existing verified lifetime mechanisms only within this scope; do not invent a broad architecture.
PROHIBITED: Canonical product-code publication, Docker build/deployment, operational socket/service/systemd/DB/download/data changes, modifications to protected candidates, Stage11, NAS/Jellyfin, test skips or weakened safety expectations.
EXECUTION_STATUS: AUTHORIZED; implementation begins after matching approval records are remotely read back.


## SEPARATE APPROVED EXECUTION RESULT — Active socket replacement race fix (2026-10-21)

> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
WRITER_RACE_FIX=BLOCKED
ACTIVE_LISTENER_SAFETY=PASS
IDENTITY_COLLISION_SAFETY=PASS
REPLACEMENT_RACE_SAFETY=PASS
MULTIPROCESS_SAFETY=PASS
STALE_SOCKET_RECOVERY=FAIL
WRITER_SMOKE=FAIL
DB_REPLAY_REGRESSION=PASS
UNSAFE_UNLINK_MUTATION_DETECTION=PASS
PYTHON_SYNTAX=PASS
GIT_DIFF_CHECK=PASS
PRODUCTION_WRITER=UNCHANGED
CANONICAL_PRODUCT_CODE=NOT_PUBLISHED
DOCKER_IMAGE_BUILD=NOT_RUN
PRODUCTION_DEPLOYMENT=NOT_RUN
OPERATIONAL_RESOURCE_CHANGES=NONE

CANDIDATE: /tmp/dldws001-writer-race-fix-20261021, branch codex/dldws001-writer-race-fix-20261021, base 6d02dbcc22367cd184017a6e0b5d451f0cd3e9d1. Only teddy_library_discovery_writer.py, teddy_library_discovery_writer_smoke.py and the new Writer-only teddy_library_discovery_writer_race_smoke.py differ; all remain uncommitted in the isolated candidate. The previous failing smoke was transplanted exactly (SHA-256 d1a20a2ad8435499914d5faf238a8f9da5a693b27c0304f40b22d92f854d34b4), without deleting/skipping/changing its requirements. Prior failure evidence hashes still match; release and B-option working trees remain clean.

SAFE BOUNDARY: Replaced only _prepare_socket_parent's automatic unlink block with WRITER_UNAVAILABLE. Existing type/owner/parent/probe and already-disappeared-path handling remain. There is no unlink call left in the Writer implementation, so this cleanup path cannot delete a noncooperating replacement after the last check, with or without colliding metadata. No advisory lock or repeated stat/connect is claimed to make deletion atomic. Fresh Unix bind arbitrates competing creators without deleting the losing process's path. This does not prevent unrelated processes from deleting a path themselves.

VERIFICATION: Python 3.10.22 ran 8 focused tests successfully: real active-listener preservation; both unchanged distinct/colliding replacement fixtures; real replacement after the final lstat result was captured; parent/type/symlink/owner and EACCES/EAGAIN/ETIMEDOUT/EIO boundaries; DB preflight/RECONCILED/replay/ALREADY_RECONCILED; and detection of an unsafe unlink mutant even if it returns WRITER_UNAVAILABLE. Real path/listen/health and no-unlink checks passed. Six independent spawned Python processes exercised two simultaneous fresh starts (one listener, one EADDRINUSE), two cleanup attempts against that active winner, and two against its retained stale path after shutdown. All exited normally with zero unlink calls; the winner kept its path and health READY after concurrent cleanup attempts. Syscall spy wrappers passed through real operations; no mock socket/backend replaced these checks.

COMPATIBILITY BLOCK: The preserved entire Writer smoke returns 1 at line 316, where direct-mode restart requires automatic stale cleanup. The safe candidate refuses the retained stale socket with WRITER_UNAVAILABLE. Thus normal direct-mode restart after a retained path and automatic stale recovery are not restored: STALE_SOCKET_RECOVERY=FAIL, WRITER_SMOKE=FAIL and overall BLOCKED. The recovery test has not been relaxed. DB_REPLAY_REGRESSION=PASS is scoped to a separate synthetic test using explicit fixture-owned cleanup after its sole server was closed; it is not automatic Writer recovery evidence.

DESIGN DECISION REQUIRED: The current direct-mode interface has no exclusive pathname-lifecycle authority against noncooperating replacements. Safe automatic unlink was not demonstrated. The existing B-option delegates path ownership to systemd and adopts an inherited FD, but its legacy cleanup is unchanged; it was inspected read-only and not imported or deployed. Decide whether to retire direct-mode automatic reclamation and align canonical startup with the already tested systemd-owned lifecycle before implementing compatibility changes. Do not publish/build/deploy this blocked candidate.

EVIDENCE: /tmp/dldws001-writer-race-fix-evidence-20261021-8_n_7ns6/validation-summary.json, SHA-256 d7a7adee3ddc2570e5b770904304bb1947e05388a4286fb1334602cac0ce45d4; race-safety-python310.log (4c5935c8b94f57d1852d9c415202b91c2412f7150214f447ec22bb27b853056a); preserved-full-writer-smoke-python310.log (10377bfa5c5812db715d6ed9cc7ae13c78dc77176a575fb8675ad7ccea790635); safety-and-compatibility.md plus both candidate patches. Candidate Writer SHA-256 b8f6f638231bb13bb8dabcb5a3bb28907d515985c3ab8d17109cb801311c5c55; new race smoke SHA-256 bf004f58dde5e96c231602f2f86fff8f297fef4fdf526b01909eba38e60e5662.

NEXT: User decision on retiring automatic direct-mode stale cleanup and using the existing systemd-owned socket lifecycle; no further implementation or operational change follows automatically.


## SEPARATE APPROVED EXECUTION — Legacy image eight-file overlay candidate (2026-10-21)

> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
USER_APPROVAL: Prepare and verify an isolated derivative of parent image sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573 for failed-download bulk retry UI/API and bounded redacted SpoofDPI diagnostics, using final runtime snapshot /tmp/dldws001-legacy-runtime-20261021 and feature commit 453011a0f9c71ccf7a4ab6cfef96b375213211a1.
RUNTIME_ALLOWLIST: /app/app.py, /app/teddy_entrypoint.py, /app/teddy_routing.py, /app/teddy_bootstrap.py, /app/templates/index.html, /app/templates/teddy-reliability.js, /app/teddy_downloader_admin.py, /app/teddy_spoofdpi.py only. Keep build recipe, tests and manifests outside copied runtime. Preserve authentication/CSRF, shared queue/state locks on all admission routes, MP4/ENOSPC/fragment protections, health-only, routing, Selkies and max_concurrent=4.
BOUNDARY: New isolated directory; no changes to original snapshots/candidates. Allow an isolated no-network Docker build and synthetic tests only, with exact parent and final filesystem-difference verification. If Docker access is denied, do not escalate or change permissions: record build BLOCKED and provide an operator build command; host-only evidence does not count as final-image evidence.
PROHIBITED: Production container/image/Compose/service/data changes, real retry/download/MP4 work, Docker pull or package installation, docker commit, canonical product publication, any Writer change or Writer safety PASS/full canonical-build PASS claim, reintroduction of Downloader server restart, Stage11/NAS/Jellyfin/backup changes.
EXECUTION_STATUS: AUTHORIZED; candidate edits start only after matching approval records are remotely read back. Writer race and full canonical-build findings remain unresolved and preserved.

## RESULT — Legacy image eight-file overlay candidate, Docker access blocked (2026-10-21)

Shared task DLDWS-001; contract 1.0.0; matching scope downloader,discovery-writer-safety. Execution approval was published and read back at 09ccfa8fb1f618af1c5c6409b9c4b0e574acd6a7. Existing approvals, failures, deployment evidence and Writer race findings remain preserved.

OVERLAY_BUILD=BLOCKED. A read-only image inspection was denied at unix:///var/run/docker.sock. No Docker permission change or escalation was attempted; no build, image creation, image save, test container or production container operation occurred. The approved parent sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573 could not be independently inspected in the current Docker session. NEW_IMAGE_ID=NONE. Planned tag only: missav-dlp-web:dldws001-legacy-overlay-20261021 (not created).

CANDIDATE: /tmp/dldws001-legacy-overlay-20261021. Exactly eight runtime files are staged in context/runtime: app.py, teddy_entrypoint.py, teddy_routing.py, teddy_bootstrap.py, templates/index.html, templates/teddy-reliability.js, teddy_downloader_admin.py, teddy_spoofdpi.py. All six protected snapshot SHA-256 values match; original clean release checkout at c4c00605af6ea7ae9109a99ae39e8ecf76fd5c30 includes feature 453011a0f9c71ccf7a4ab6cfef96b375213211a1 and remains clean. No whole-file canonical replacement was applied over the built runtime. Eight candidate hashes and source/parent provenance are in manifest.json. Eighty-seven other existing Python function bodies remain unchanged.

HOST-ONLY VALIDATION: Python 3.10.22 synthetic suite PASS, 12 test methods. Actual Flask test_client + existing auth + installed bulk routes exercise login, session CSRF, selection, actual legacy MP4-aware retry callback, shared existing task-state lock, auto/manual/bulk admission race, routing/new-task/resume serialization, queue deduplication, unknown lock/MP4 fail-closed, storage/inode failures, partial results and fragment preservation. The unchanged MP4 queue lock was exercised by three separate synthetic processes without media conversion. Existing health-only guards and bootstrap authentication order remain intact. SpoofDPI fake-process tests preserve argv and two-second observation, bounded output, exit-code diagnostics and credential/URL/IP redaction. No normal app import, download/MP4 worker, operational data mount or external network request was used.

BROWSER: Chromium 156.0.8078.4 / Node v24.22.0, ten synthetic mock-API scenarios PASS, desktop 1440x900 and mobile 390x844. Confirm/cancel, duplicate-click protection, partial results, storage/inode errors, refresh, existing individual retry/settings save and absence of Downloader server restart were verified. Zero uncaught JavaScript errors or unexpected console errors; three console events were expected negative HTTP responses. The initial sandbox loopback bind EPERM and successful isolated localhost run are separately preserved. Existing tool dependencies were reused without installation.

BUILD-PROOF TOOLING: Explicit eight-COPY, local image-ID FROM Dockerfile; no package install, repository COPY, pull, RUN, docker commit or full canonical Dockerfile. build_candidate.py is prepared but not executed: checks parent/image-store space/tag collision/input hashes, performs one offline build, validates saved-image parent layers/eight-file delta/Writer hashes, then runs the same synthetic suite against the final image without normal app startup. Its archive verifier passed two host synthetic tests, rejecting five unsafe mutations. This tooling is not evidence of an actual image build or final-image PASS.

FINAL-IMAGE STATUS: Parent local-presence verification BLOCKED; filesystem delta, Writer hash readback and image-internal execution NOT_RUN. FLASK_AUTH_CSRF=PASS, QUEUE_RACE_SAFETY=PASS, MP4_ENOSPC_FRAGMENT_SAFETY=PASS, SPOOFDPI_DIAGNOSTIC=PASS and UI_DESKTOP_MOBILE=PASS refer only to the executed host candidate checks. No Writer file was changed or included in the overlay; WRITER_SAFETY_ISSUE=UNRESOLVED. SERVER_RESTART_FEATURE=EXCLUDED. This is not a full canonical-build PASS.

EVIDENCE: manifest.json; evidence/result.json; evidence/artifact-audit.json; evidence/runtime.patch; evidence/host-offline-results.json and host-offline.log; evidence/browser/browser-results.json and synthetic desktop/mobile screenshots; evidence/build-proof-tests.log; evidence/artifact-hashes.json. Syntax and runtime diff whitespace checks PASS. README.md explains all limits and the unexecuted operator path.

PRODUCTION_DEPLOYMENT=NOT_RUN; REAL_DOWNLOAD_TEST=NOT_RUN; canonical product publication NOT_RUN; operational writes by this execution NONE. Existing Downloader/Writer/Gluetun/Selkies, user max_concurrent=4, download records/fragments, backup, NAS/Jellyfin and Stage11 were not touched.

NEXT: In an authorized root@downloader session with existing Docker access, run once:
python3 /tmp/dldws001-legacy-overlay-20261021/build_candidate.py
Preserve the new image ID and final-image evidence; do not deploy. If the fixed local-image-ID legacy builder or any safety verification fails, stop without fallback, pull or automatic retry.

RECORD FORMAT: Structural validation found historical TASK_ID/CONTRACT_VERSION/REQUIRES_WORKSTREAMS lines duplicated as live metadata in both existing ACTIVE_WORK records (five copies before this execution approval, six afterwards). Every value matched the current DLDWS-001 / 1.0.0 / downloader,discovery-writer-safety metadata. Historical copies are now blockquoted without changing their values or evidence; only the first live header remains machine metadata. No contract, router, workstream state or authorization scope was changed.

## SUPPLEMENTAL SAFETY GATE — State-file ENOSPC silently accepted by legacy retry (2026-10-21)

Shared scope remains DLDWS-001, contract 1.0.0, downloader,discovery-writer-safety. Preserve the previous 12 host test PASS results and ten browser PASS scenarios, but they are insufficient for the overall candidate safety gate. This supplemental finding supersedes the preceding suggestion to proceed directly to an operator build.

CONFIRMED SYNTHETIC FAILURE: The exact candidate app.py save_tasks body catches every Exception and discards state-file write errors. A separate regression used the actual extracted save_tasks and actual legacy safe_retry_task callback through the installed/authenticated Flask bulk API. Only synthetic state, auth and fragment files were used. Injecting ENOSPC at state-file open returned HTTP 200, succeeded=1, failed=0 and queued one task. The old on-disk synthetic record and fragment remained unchanged, but the in-memory record/retry count changed. Persistence failure was not observable by the retry callback. This is an inherited legacy persistence behavior exposed by the new bulk path, not evidence that production experienced an ENOSPC write during this investigation.

STATE_PERSISTENCE_SAFETY=FAIL. MP4_ENOSPC_FRAGMENT_SAFETY=FAIL for the aggregate candidate gate; MP4 protection, byte/inode preflight and synthetic fragment-preservation checks themselves retain their narrower PASS evidence. FLASK_AUTH_CSRF=PASS; QUEUE_RACE_SAFETY=PASS; SPOOFDPI_DIAGNOSTIC=PASS; UI_DESKTOP_MOBILE=PASS, all host-only. Total host safety methods: 12 PASS plus this additional FAIL. The failing assertion and result are preserved, not removed, skipped or converted into expected success.

OVERLAY_BUILD=BLOCKED for both Docker API denial and this confirmed safety gap. NEW_IMAGE_ID=NONE; CHANGED_RUNTIME_FILES=8 in the isolated source candidate only. build_candidate.py now rejects the failed persistence gate before making any Docker call. The direct Docker command in README is documentation only and must not bypass that guard. No image build or final-image execution occurred.

SCOPE STOP: The app.py allowlist authorized SpoofDPI diagnostics, shared admission lock and auto-retry serialization; it did not authorize redesigning the existing task-file persistence policy. Do not silently add a new writer or globally change normal startup/download error propagation. Determine the smallest approved correction that makes failed state persistence reject queue admission and preserves existing records, then rerun the retained failing regression before building. No further product edits were made after confirming this failure.

EVIDENCE: /tmp/dldws001-legacy-overlay-20261021/tests/state_persistence_probe.py; evidence/state-persistence-probe.json; evidence/state-persistence-probe.log; updated evidence/result.json, README.md and guarded build_candidate.py. The original six snapshot hashes remain unchanged, release checkout remains clean and all runtime changes remain within the eight-file candidate. No Writer runtime file was changed; Writer safety remains UNRESOLVED.

PRODUCTION_DEPLOYMENT=NOT_RUN; REAL_DOWNLOAD_TEST=NOT_RUN; production resource writes NONE; canonical product publication NOT_RUN. Existing Downloader, settings/max_concurrent=4, task records, fragments, Writer/Gluetun/Selkies, backups and Stage11 remain untouched by this work.

NEXT: Approve the minimal persistence/admission safety correction and revalidate the preserved failing ENOSPC regression. Do not build or deploy this candidate while the safety gate is FAIL.

## SEPARATE APPROVED EXECUTION — Retry state persistence failure correction (2026-10-21)

Shared task DLDWS-001; contract version 1.0.0; required workstreams downloader,discovery-writer-safety. User-approved isolated correction follows the preserved ENOSPC failure recorded in the previous result. Existing failure evidence must remain unchanged.

OBJECTIVE: A retry may enter the download queue only after its updated task state has been durably and verifiably saved. On storage failure, reject queue admission and preserve the prior task file bytes, in-memory task record/retry count, and existing parts data.

ALLOWED PRODUCT SCOPE: Modify only the minimum existing files among the already approved eight-file legacy overlay runtime set, specifically app.py, teddy_entrypoint.py, teddy_downloader_admin.py if necessary. A retry-only checked/atomic state persistence path is permitted; a global rewrite of save_tasks or a general persistence framework is not. Keep changes isolated under /tmp/dldws001-legacy-overlay-persist-20261021. Existing failure test/evidence under /tmp/dldws001-legacy-overlay-20261021 are immutable. New synthetic tests, test-only gate changes, and evidence are permitted.

REQUIRED CHECKS: Retain and pass state_persistence_probe.py semantics; cover ENOSPC at open, partial write, flush/fsync, replace, and post-replace durability failure where safely injectable; confirm prior task-file bytes/hash, per-task memory state, queue, and parts hashes; exercise successful retry; retain auth/CSRF, MP4, capacity/inode, shared-lock and duplicate-queue checks. Do not overwrite unrelated task state during rollback. If restoration after an uncertain replace cannot be proven, fail closed and report the precise remaining limitation.

PRESERVE: Existing 12 synthetic host PASS results, ten Chromium scenarios, the original failing probe/result, all prior approvals and Writer failure history. UI/SpoofDPI/Writer changes are excluded. Maximum download concurrency stays 4. No Downloader server restart control is added.

PROHIBITED: Docker build, production deployment/restart/retry/download, production or NAS/Jellyfin/Stage11/Writer data/service changes, canonical product publication, test deletion/skip/weakening, global save_tasks policy change, or widening beyond the existing eight runtime files.

EXECUTION_STATUS: AUTHORIZED only after this matching approval block is remotely read back from both workstreams. The previous build failure remains unresolved until the retained persistence regression passes. Even if this correction passes, no image build is authorized in this execution.


## EXECUTION RESULT — DLDWS-001 ENOSPC retry state persistence correction (2026-10-21)

ISOLATED_RESULT=PASS
STATE_PERSISTENCE_SAFETY=PASS
ENOSPC_RETRY_BLOCK=PASS
MEMORY_STATE_PRESERVED=PASS
TASK_FILE_PRESERVED=PASS
QUEUE_UNCHANGED_ON_FAILURE=PASS
FRAGMENTS_PRESERVED=PASS
AUTO_MANUAL_BULK_RACE=PASS
FLASK_AUTH_CSRF=PASS
MP4_ENOSPC_SAFETY=PASS
OVERLAY_SAFETY_GATE=PASS
DOCKER_IMAGE_BUILD=NOT_RUN
PRODUCTION_DEPLOYMENT=NOT_RUN
WRITER_SAFETY_ISSUE=UNRESOLVED

The isolated candidate is `/tmp/dldws001-legacy-overlay-persist-20261021`. Only `app.py` and `teddy_entrypoint.py` changed among the eight allowlisted runtime files. Retry persistence is checked through same-directory temporary write, flush/fsync, readback, atomic replacement and directory fsync before queue admission. On tested failures, the affected in-memory task and retry count, previous task-file bytes, queue, and synthetic parts remain unchanged. The legacy global `save_tasks()` policy is unchanged.

Evidence: retained failure replay now reports succeeded=0, failed=1, queue_entries=0; persistence fault injection 11/11 PASS; existing Python 3.10.22 host regression suite 12/12 PASS. Existing Chromium 10-scenario PASS was reused without rerun because no HTML/JavaScript changed. Prior failing evidence remains preserved with SHA-256 `d32e553ce3150f8bd7727e9066ad54b656174962531ef8f0d366e8d18909e3f1`.

Limitation: if directory fsync fails after replacement and also during rollback, retry is denied and the tested live task bytes/memory and queue are restored, but crash durability remains UNKNOWN while the filesystem persistently rejects fsync; manual reconciliation is required.

No production resource changed. Canonical product code was not published. Next action requires a separate approval for Docker build and final-image offline verification; this execution does not authorize either.


## SEPARATE APPROVED EXECUTION — legacy image overlay build and final offline verification

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval in the DLDWS-001 overlay-build request.
CANONICAL_BASE: e4460e140d4bb7882b0fdea64a09dca90c610809
> TASK_ID: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety

This separate execution authorizes only an isolated overlay build based on the verified candidate /tmp/dldws001-legacy-overlay-persist-20261021 and final-image offline verification. The source candidate is immutable. Build and evidence output must go to a fresh isolated copy at /tmp/dldws001-overlay-build-20261022 and its own evidence directory. Use the exact local parent image ID sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573; reserve only the new tag missav-dlp-web:dldws001-legacy-overlay-persist-20261022.

### AUTHORIZED_SCOPE
- Verify the source candidate manifest, hashes, prior persistence/host/browser evidence, parent image, disk and inode capacity, and existing Downloader container state before building.
- Reuse only the allowlisted eight runtime files. Prove the final image adds/replaces exactly those eight files, preserves the exact parent layers and inherited runtime configuration, and leaves Discovery Writer files unchanged.
- Build one isolated candidate image with no pull, external network, package installation, docker commit, production volume, or source-candidate mutation.
- Run only bounded, network-disabled synthetic tests against that final image. Record any verification that cannot safely be completed as INCOMPLETE.
- If Docker API access is denied or any preflight is unknown, stop without privilege escalation and record BLOCKED_DOCKER_ACCESS or the specific gate.

### PROHIBITED_SCOPE
No production deployment, Downloader container start/restart/replace, download or bulk retry, production data or parts access, Writer/Gluetun/Selkies/Stage11/NAS/Jellyfin changes, existing image deletion, canonical product code publication, or Writer safety fix. The known Writer race and full canonical Dockerfile smoke failure remain unresolved; this overlay cannot be reported as resolving them. No retry of a failed build or test without a new decision.

### ACCEPTANCE_AND_BOUNDARIES
Report the exact parent and new image IDs, allowlisted runtime diff, final-image offline test results, UI evidence and its provenance, Writer-file immutability, existing production container immutability, and unresolved gaps. Keep this approval active only for this one isolated build/verification execution. It does not authorize operational deployment.


## EXECUTION RESULT — DLDWS-001 overlay build and final offline verification (2026-10-22)

OVERLAY_BUILD=BLOCKED
PARENT_IMAGE_ID=sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573 (pinned in manifest; local daemon inspect NOT_RUN)
NEW_IMAGE_ID=NONE
RUNTIME_FILE_DIFF=INCOMPLETE (source context contains exactly the eight allowlisted files with matching hashes; final image layer proof NOT_RUN)
FLASK_AUTH_CSRF=INCOMPLETE (candidate host suite included this and passed 12/12; final image NOT_RUN)
STATE_PERSISTENCE_SAFETY=INCOMPLETE (candidate fault suite 11/11 and retained ENOSPC probe PASS; final image NOT_RUN)
QUEUE_RACE_SAFETY=INCOMPLETE (candidate host suite PASS; final image NOT_RUN)
MP4_ENOSPC_FRAGMENT_SAFETY=INCOMPLETE (candidate host suite PASS; final image NOT_RUN)
SPOOFDPI_DIAGNOSTIC=INCOMPLETE (candidate host suite PASS; final image NOT_RUN)
UI_VALIDATION=INCOMPLETE (prior Chromium 10/10 PASS reused candidate UI hashes; final image linkage NOT_RUN)
WRITER_FILES_UNCHANGED=YES in the source overlay allowlist; final image NOT_VERIFIED
PRODUCTION_CONTAINER_UNCHANGED=YES (no Docker-mutating command was issued; live state inspection NOT_RUN)
PRODUCTION_DEPLOYMENT=NOT_RUN
REAL_DOWNLOAD_TEST=NOT_RUN
WRITER_SAFETY_ISSUE=UNRESOLVED

The source candidate manifest SHA-256 is a2b5c134528aea387fc93fd8d25c56e88c5c1a47c6408562536dd4fd9ab60b7f. All eight runtime hashes and the nine-file Docker context (Dockerfile plus eight runtime inputs) matched; the earlier failing-probe evidence SHA-256 d32e553ce3150f8bd7727e9066ad54b656174962531ef8f0d366e8d18909e3f1 remains preserved. The source candidate was not modified.

Docker access was denied by a read-only docker info call in hostname downloader, LXC, UID 0/GID 0: permission denied connecting to /var/run/docker.sock (mode 0660, owner 0:65534). No permission change or escalation was attempted. Parent image and production container inspect, build, image run, and final-image tests therefore were not run.

A separate byte-verified build copy is prepared at /tmp/dldws001-overlay-build-20261022. Its only build-script change is the unique candidate tag missav-dlp-web:dldws001-legacy-overlay-persist-20261022; its Docker context retains the eight manifest hashes. Exact command: cd /tmp/dldws001-overlay-build-20261022 && python3 build_candidate.py. The script reruns all preflight gates, builds with pull disabled and network none, proves image layers, and runs only bounded synthetic final-image tests. It stops on any mismatch or Docker API denial.

Evidence: /tmp/dldws001-overlay-build-20261022/BUILD_EXECUTION.md; evidence/static-build-preflight.json; evidence/docker-access-preflight.json; evidence/overlay-build-result.json. Existing Writer race and full canonical Dockerfile smoke failure remain unresolved. No image was created and no production resource was changed.


## SEPARATE APPROVED EXECUTION — overlay evidence record and read-only deployment preflight

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval in the DLDWS-001 overlay build success record and deployment preflight request.
CANONICAL_BASE: 10e1e332c3333451c05c16c9181cf88a242d2081
> TASK_ID: DLDWS-001
REQUIRED_WORKSTREAMS: downloader,discovery-writer-safety

This separate execution authorizes (1) recording the operator-supplied overlay build and final UI extraction results with their provenance and limitations, and (2) read-only inspection of the existing CT108 Docker/Compose configuration, backup metadata/integrity evidence, rollback prerequisites, and Writer restart/socket-lifecycle risk. Read the operator evidence if accessible; otherwise label it user-provided and do not claim direct verification. Do not inspect or expose secret values.

### AUTHORIZED_SCOPE
- Record the reported parent image sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573, overlay image sha256:14f8c831d692db0a0d4f0f3b70eac0ca840b1daf0a66927aebc578eaf6541c4d, tag missav-dlp-web:dldws001-legacy-overlay-persist-20261022, build result, and extracted UI hashes, distinguishing operator-provided evidence from locally read-back evidence and from prior Chromium results.
- Read-only CT108 inspection of the named Compose files, current Downloader image/container, effective topology and dependencies, relevant backup path metadata and existing verification records, and rollback feasibility.
- Append results to both workstream active files and the canonical handoff after inspection; preserve all prior history.

### PROHIBITED_SCOPE
No Docker container/image mutation, build, run, exec, start, stop, restart, recreate, Compose apply, retry/download, production data access beyond read-only metadata specifically listed above, backup extraction/modification, Writer socket cleanup/systemd change, Gluetun/Selkies/Stage11/NAS/Jellyfin changes, product code, contract/router changes, or deployment. No privilege escalation or permission workaround. Do not infer Writer restart safety from unchanged overlay files alone.

### ACCEPTANCE_AND_BOUNDARIES
Record PRODUCTION_DEPLOYMENT=NOT_RUN. If CT108, Docker, Compose, or backup evidence is unavailable, report the relevant gate as INCOMPLETE/BLOCKED without guessing. Keep the known Writer socket race unresolved. A deployment readiness conclusion must account for unverified Writer restart safety and backup recovery; this approval does not authorize deployment.

EXECUTION_STATUS: AUTHORIZED only after this matching block is remotely read back from both workstreams.

## EXECUTION RESULT — overlay evidence record and read-only deployment preflight (2026-10-22)

BUILD_EVIDENCE_RECORDED=PASS
UI_EVIDENCE_RECORDED=PASS
COMPOSE_PREFLIGHT=INCOMPLETE
BACKUP_ACCESS=INCOMPLETE
BACKUP_INTEGRITY=INCOMPLETE
ROLLBACK_PLAN=INCOMPLETE
ROLLBACK_TEST=NOT_RUN
WRITER_RESTART_SAFETY=INCOMPLETE
DEPLOYMENT_READINESS=BLOCKED
PRODUCTION_DEPLOYMENT=NOT_RUN
PRODUCTION_CONTAINER_UNCHANGED=YES for this inspection only; live daemon state could not be read
GITHUB_READBACK=pending

The recorded build result is operator-originated. The evidence directory was accessible and its artifacts were read back locally at /tmp/dldws001-overlay-build-20261022/evidence/operator-build-oylfwt00. image-integrity.json reports PASS, parent image sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573, new image sha256:14f8c831d692db0a0d4f0f3b70eac0ca840b1daf0a66927aebc578eaf6541c4d, tag missav-dlp-web:dldws001-legacy-overlay-persist-20261022, exactly eight changed runtime files, exact parent layers preserved, and Writer files unchanged. The candidate-image.tar is 342,911,488 bytes with SHA-256 96853b690cc099fe006350b00d45c99249dfe754bbcf02dd73de54db6066f1e4. final-image-tests.json reports 23 synthetic tests, 0 failures/errors, app_imported=false, workers_started=false, production_mounts=false and external_requests=0. These artifacts substantiate the operator run but are not a fresh Docker daemon reproduction.

UI extraction at /tmp/dldws001-final-ui-20261022.Eenyxd was read back. index.html SHA-256 a09930a0dd298e11ec12d891da13cc7a38b1a80a2d1bbb313234ea389dcbad7b and teddy-reliability.js SHA-256 b8204eee2c668c9c1fb8bcd780bd7301a61a0c1b2b5f2f153af7f7c77d698ae9 match both the stated hashes and the final image-runtime assets byte-for-byte. The bulk retry label is present and the Downloader restart label/API markers checked are absent. This is static asset verification; Chromium was not run against the final image. The earlier Chromium 10/10 result remains prior evidence, not a final-image browser run.

Read-only docker info/image inspect/container inspect calls were denied by permission on /var/run/docker.sock in hostname downloader, UID/GID 0:0. No permission change or escalation was attempted. Therefore the current container ID/state/image, live Compose labels, local availability of either image, current max_concurrent value, and live Gluetun/Selkies states remain unverified. No Docker-mutating call was issued.

All four supplied Compose/env paths exist. A read-only docker compose config using the specified file order and gluetun.env resolved successfully: project missav-dlp-web; Downloader service missav-dlp-web declares image missav-dlp-web:stage13-ui-24fc73a, 31 environment keys, 14 mounts, port 58000:5000, group_add 988, the /run/teddy-library-discovery-writer directory as a read-only mount, and depends_on gluetun. Both Selkies services declare dependencies on the Downloader. Secret values were not emitted. This proves the supplied files parse together, not that they are the files currently applied to the live container. The new overlay image is not the image currently named in this resolved configuration. Compose compatibility and live drift comparison remain incomplete.

The Data_5TB backup path /mnt/pve/Data_5TB/dldws001-backups/backup-20261020-110732-TbdQOd/data.tar and mount are absent in this LXC; no archive listing, checksum, extraction or restore was attempted. Earlier user-submitted Proxmox backup/restore results remain historical evidence only and do not establish current accessibility or integrity.

Rollback plan (not executed): if a separately approved deployment later fails, first stop further Downloader actions and capture the then-current task/settings/fragments state; do not run compose down or restore an old backup over changed data. Verify the exact currently running image, original Compose inputs and backup accessibility. If state is safe for the older application, apply an image-only override to the exact verified old image ID and target only missav-dlp-web with dependency handling disabled; leave Writer, Gluetun and Selkies untouched. Then verify Downloader health and the unchanged dependency/socket state. Do not restore data unless a separate comparison proves it is necessary and safe. This plan is INCOMPLETE until the old image is confirmed locally, live Compose identity is verified, backup is accessible, and Writer reconnection risk is resolved.

Writer risk remains unresolved. The parsed Compose contains no Writer service; it only mounts the Writer socket directory read-only. In this LXC, lstat sees a socket path with mode 0660, uid 0 and gid 65534, while Compose adds supplementary GID 988. systemctl queries did not establish Writer unit state and ss showed no matching listener line; neither proves the live Writer state. The known active-socket cleanup race is still unresolved, and no evidence proves restart/reconnection is safe. Do not infer safety from unchanged Writer files in the overlay.

No production container, image, data, backup, Writer, Gluetun, Selkies or Stage11 resource was intentionally changed. The result is blocked for deployment approval because the live Docker state, backup access/integrity, max_concurrent value and Writer restart safety are not verified. The prior build BLOCKED record remains historical; this operator build PASS record supplements it and does not resolve the Writer issue.

Next action: from an authorized Proxmox/CT108 operator session, provide read-only confirmation of the exact live Downloader image/container/Compose labels, Data_5TB archive availability and checksum record, current max_concurrent=4, and Writer listener/service state; then reassess deployment separately.

## SEPARATE APPROVED EXECUTION — Downloader-only overlay deployment

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval for one production replacement of the missav-dlp-web Downloader container using the verified overlay image, only if every stated safety gate passes.
CANONICAL_BASE: bc238f2ff79a07fa1dcc40133affdde54782bb8d
> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety

### AUTHORIZED_SCOPE
- Read-only preflight of the exact CT108 container, original four Compose files in their recorded order, environment file, pinned old/new image IDs, download state, max_concurrent, dependencies, Writer socket/unit/listener, and backup evidence.
- If all mandatory gates pass, at most one Compose replacement of the missav-dlp-web service only, with --no-deps --no-build --pull never, and post-deployment read-only checks. If Codex lacks Docker API access, prepare and statically validate a guarded deployment script and a separate rollback script for the operator; do not bypass access controls.
- Roll back the Downloader only once if the approved conditions make it safe. Never restore a backup over changed data automatically.

### FIXED_TARGETS
Old image: sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573
New image: sha256:14f8c831d692db0a0d4f0f3b70eac0ca840b1daf0a66927aebc578eaf6541c4d
New tag: missav-dlp-web:dldws001-legacy-overlay-persist-20261022
Compose project/service: missav-dlp-web / missav-dlp-web

### PROHIBITED_SCOPE
No Writer, Gluetun or Selkies restart/recreation; no download/retry, task or parts mutation, settings change, data cleanup, backup restore, image build/pull/delete/prune, Compose source modification, Stage11/NAS/Jellyfin work, or privilege escalation. The unresolved Writer socket cleanup race remains a hard gate; do not infer safety from unchanged Writer files.

### MANDATORY_GATES
Fail closed if exact image/container IDs or status differ; Compose file order, project/service, or image-only diff is not exact; max_concurrent is not 4; running/queued/MP4 work or automatic retry risk exists; tasks/fragments cannot be verified preserved; Writer socket listener/systemd socket is not healthy; Gluetun/Selkies status is unknown; old image is unavailable; the backup file and SHA-256 cannot be matched; or overlay image integrity is not verified. Do not stop work or alter settings to make a gate pass.

### ACCEPTANCE_AND_BOUNDARIES
Deployment is authorized only after all mandatory gates pass. If Docker API access is denied, no deployment call is permitted; provide the guarded scripts and exact operator command. Preserve historical BLOCKED records. Keep Writer safety status separate from Downloader feature validation.

EXECUTION_STATUS: AUTHORIZED only after this matching approval block is remotely read back from both workstreams.

## EXECUTION RESULT — Downloader-only deployment (2026-10-22)

DEPLOYMENT_PREFLIGHT=BLOCKED
PRODUCTION_DEPLOYMENT=NOT_RUN
LIVE_IMAGE_ID=UNKNOWN (Docker inspect was denied by /var/run/docker.sock permissions)
COMPOSE_PRESERVED=YES (the four recorded source files and environment file were unchanged; read-only Compose parsing and the image-only model comparison passed; comparison to the live container remains unavailable)
DOWNLOAD_DATA_PRESERVED=INCOMPLETE (read-only state matched the recorded baseline: max_concurrent=4; four failed ENOSPC jobs at retry limit 30; four .parts directories, 8,637 fragments and 16,996,662,891 bytes. No deployment or data write occurred.)
WRITER_UNCHANGED=INCOMPLETE (no Writer lifecycle operation was issued; systemd and listener state could not be read. The observed socket path was mode 0660, uid 0, gid 65534; the required client GID 988 access was not proven.)
GLUETUN_SELKIES_UNCHANGED=YES (no lifecycle operation was issued; live IDs/status could not be independently inspected)
LOGIN_UI_API=INCOMPLETE
NO_SUBMISSION_WINDOW=NOT_CONFIRMED (the scripts require explicit operator acknowledgement but do not disable admission)
ROLLBACK_READY=NO (guarded script prepared; live image/config/data, backup and Writer gates are not established)
ROLLBACK_EXECUTED=NO
WRITER_SAFETY_ISSUE=UNRESOLVED

The candidate scripts are isolated under `/tmp/dldws001-downloader-deploy-20261022`: deploy.py SHA-256 `cb91439a1ff1eb390628224ba71f7bafe3baaff32d86a35bf5dd0f901f9d9d32`; rollback.py SHA-256 `ed481ef0609683007b9850c79f2eb822bdfaaf5cf65a80ece117412cb0055078`. Both passed Python syntax compilation and static command review; neither was executed. The only Compose lifecycle calls in those scripts are one service-targeted `up` per script, with `--no-deps --pull never --no-build`. No stop/down/restart/run/exec/prune or privilege escalation is present.

Blocking evidence: Docker API access is denied; the Data_5TB mount and `data.tar` are absent in this LXC and the archive SHA-256 is not available in the recorded handoff; systemd Writer state and a matching socket listener are not readable; the MP4 lock holder cannot be established in this environment. Historical operator build/image/UI evidence remains provenance-labeled and does not resolve these live gates.

PRODUCTION_CONTAINER_CHANGED_BY_THIS_EXECUTION=NO

Next action: from the authorized CT108/Proxmox operator environment, collect current read-only Docker/image/container and dependency state, the mounted backup archive SHA-256 plus source-manifest path, and Writer socket/unit/listener/client-GID evidence. Rerun no lifecycle command unless all gates then pass.


## SEPARATE APPROVED EXECUTION — Downloader deployment backup evidence gate correction (2026-10-22)

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval for isolated review and minimum modification of the Downloader deploy/rollback scripts’ backup-evidence verification path, with synthetic offline validation only.
CANONICAL_BASE: beff9da5480e4581c9816855f51d02975d5e6755
> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety

### AUTHORIZED_SCOPE
- Preserve the original scripts and work only in a fresh isolated copy.
- Inspect the existing backup gate, state-file contract, manifest role, and deploy/rollback call boundaries.
- If the actual source-manifest identity and a trusted Proxmox-to-CT108 evidence path can be established, make only the minimum backup-evidence verifier change and run synthetic offline tests for valid evidence and tamper/replay/path rejection. Keep every other deployment and rollback gate unchanged.
- If manifest provenance or attestation trust cannot be established, fail closed and document the blocker without claiming a passing gate.
- Record the result and provenance in this file and the canonical handoff.

### PROHIBITED_SCOPE
No production deployment, rollback execution, Docker image/product-code change, image/container lifecycle action, data or settings change, Writer/Gluetun/Selkies change, download/retry, backup creation/restoration, Stage11/NAS/Jellyfin change, contract/router edit, or permission workaround. Do not weaken or bypass any existing safety gate. The known Writer socket cleanup race remains UNRESOLVED.

EXECUTION_STATUS: AUTHORIZED only after matching approval readback from both workstreams. This approval does not make the deployment or rollback gates PASS and authorizes no lifecycle command.


## EXECUTION RESULT — DLDWS-001 backup-evidence gate minimum-change review (2026-10-22)

BACKUP_GATE_DESIGN=INCOMPLETE (blocked before verifier modification because the source-manifest file path/role and trusted Proxmox-to-CT108 attestation root were not established).
PVE_ATTESTATION=NOT_RUN.
SOURCE_MANIFEST_VERIFIED=NOT_RUN (the recorded digest exists, but the actual source-manifest file and its role were not identified).
CT108_EVIDENCE_VALIDATION=INCOMPLETE.
TAMPER_REJECTION=INCOMPLETE (no new verifier was implemented; no unsigned JSON was treated as trusted).
EXISTING_SAFETY_GATES_PRESERVED=YES (deployment and rollback scripts were copied unchanged; no guard or lifecycle path was edited).
DEPLOY_SCRIPT_STATIC_TEST=PASS (read-only AST syntax parse of isolated copy only; backup-attestation behavior was not tested).
ROLLBACK_SCRIPT_STATIC_TEST=PASS (read-only AST syntax parse of isolated copy only; backup-attestation behavior was not tested).
PRODUCTION_DEPLOYMENT=NOT_RUN.
ROLLBACK_EXECUTED=NO.
WRITER_SAFETY_ISSUE=UNRESOLVED.

The isolated review copy is /tmp/dldws001-backup-attestation-20261022. Original /tmp/dldws001-downloader-deploy-20261022/deploy.py and rollback.py remain unchanged at SHA-256 cb91439a1ff1eb390628224ba71f7bafe3baaff32d86a35bf5dd0f901f9d9d32 and ed481ef0609683007b9850c79f2eb822bdfaaf5cf65a80ece117412cb0055078. The copied files have the same hashes. No deployment state file was created.

The existing deploy.py:backup_gate() requires DLDWS_SOURCE_MANIFEST_FILE, hashes that local file against 252491423da01d4f1eeabad3e7caeaeac3e8cb23b2eb46818aba91b7be178d16, then assumes /mnt/pve/Data_5TB and the archive are mounted inside CT108. rollback.py:current_download_state() calls the same gate and compares its two-digest result to the saved deployment state. The current state schema stores archive and source-manifest hashes only. Existing Compose, task, fragment, MP4, Writer, dependency, quiet-window, one-shot and service-only protections were not changed.

The exact source-manifest path and meaning are absent from the available original scripts, deployment evidence, and canonical handoff. The known /tmp/dldws001-overlay-build-20261022/manifest.json hashes to a2b5c134528aea387fc93fd8d25c56e88c5c1a47c6408562536dd4fd9ab60b7f and has overlay fields (before, after, canonical_sha, feature_commit, parent_image_id); it is a different Docker overlay manifest and was not substituted for the backup source manifest. This CT108 session has no /mnt/pve/Data_5TB mount and did not access pve.

No authenticated PVE attestation key, pinned trust anchor, challenge/nonce exchange, or evidence-transfer mechanism is established. A plain JSON document or operator-set PASS/hash environment variable would be forgeable and is not an acceptable gate. Therefore no backup-verifier code change or synthetic verifier test was started; the explicit missing-manifest precondition requires BLOCKED. No PVE backup result is claimed by Codex.

NEXT: From the original Proxmox backup-generation records, identify the exact source-manifest path and its role, and establish an independently verifiable PVE signing/trust-anchor and one-time challenge delivery path before authorizing a verifier change.


## MANIFEST ROLE CLARIFICATION — DLDWS-001 backup evidence review (2026-10-22)

A broader read-only search found /tmp/dldws001-integration-20261019/evidence/source-manifest.json (102,407 bytes; SHA-256 313213a9bed9aacf41c5b3bc55dc7c3b86875def387886c57605f2a989cd44c0). Its top-level keys are build_result, dl001_context, dws001_b, final_candidate_files, integration_changes, integration_root, notes, and offline_results. This is integration-candidate provenance, not the Proxmox backup source manifest: its digest does not match the required 252491423da01d4f1eeabad3e7caeaeac3e8cb23b2eb46818aba91b7be178d16. The separate overlay manifest remains a third, distinct artifact at SHA-256 a2b5c134528aea387fc93fd8d25c56e88c5c1a47c6408562536dd4fd9ab60b7f. No file path/role for the required backup source manifest was established; all blocked gates and conclusions remain unchanged.


## SEPARATE APPROVED EXECUTION — Downloader UI alignment only (2026-10-22)

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval for one isolated HTML/CSS alignment change to the Downloader download-list UI, based on the template from the supplied image artifact sha256:14f8c831d692db0a0d4f0f3b70eac0ca840b1daf0a66927aebc578eaf6541c4d.
> TASK_ID: DLDWS-001
> CONTRACT_VERSION: 1.0.0
AFFECTED_WORKSTREAM: downloader

### AUTHORIZED_SCOPE
- Inspect the exact image artifact's final templates/index.html and make only the minimum HTML/CSS change in a fresh isolated candidate.
- Place the statistics badges and bulk-retry action in one flex container, vertically center-align on desktop, and adjust mobile wrapping/width while preserving the existing stats, retryFailedTasks, retryFailedCount, and bulkRetryStatus IDs, behavior, and accessibility.
- Run focused Chromium desktop/mobile rendering checks and bulk-retry UI regression checks if the isolated environment supports them. Report unavailable browser validation as INCOMPLETE.
- Record the result and evidence provenance in this active file.

### PROHIBITED_SCOPE
No JavaScript/API/download-queue/MP4/Writer/SpoofDPI change; no product-code canonical publication; no image build, production image/container modification, deployment, or restart; no production data, Stage11, NAS/Jellyfin, Gluetun or Selkies change. No widening beyond the listed HTML/CSS alignment.

EXECUTION_STATUS: AUTHORIZED for one isolated candidate and verification only. Deployment/build/publication remain NOT_RUN.

## EXECUTION RESULT — Downloader UI alignment only (2026-10-22)

UI_ALIGNMENT=PASS.
DESKTOP_MOBILE=PASS (Chromium 156.0.8078.4; 1440x900 desktop and 390x844 mobile; error badge and action button centerY both 376.78px on desktop; mobile button full-width at 44px minimum height; no horizontal overflow).
FUNCTION_REGRESSION=PASS (synthetic browser run: zero-error disabled state; 4-error count and confirmation; cancel sends no request; confirm sends one CSRF-bearing bulk request; partial success counts and list refresh; storage-block response is not shown as success; console/page errors 0).
PRODUCTION_UNCHANGED=YES (no production image/container/service/data operation was performed).

The isolated candidate is /tmp/dldws001-ui-alignment-20261022. Its only changed runtime file is templates/index.html (source image template SHA-256 a09930a0dd298e11ec12d891da13cc7a38b1a80a2d1bbb313234ea389dcbad7b; candidate SHA-256 4d379e37c76e25781ea4eda8d169af5f24d70a4d53ef74808dc088c37b85766f). The existing teddy-reliability.js is unchanged at SHA-256 b8204eee2c668c9c1fb8bcd780bd7301a61a0c1b2b5f2f153af7f7c77d698ae9. The existing stats, retryFailedTasks, retryFailedCount, and bulkRetryStatus IDs remain unique; bulkRetryStatus retains role=status and aria-live=polite. JavaScript blocks were byte-for-byte unchanged.

Image-source provenance: the supplied OCI archive was read from /tmp/dldws001-overlay-build-20261022/evidence/operator-build-oylfwt00/candidate-image.tar; its OCI manifest digest matched sha256:14f8c831d692db0a0d4f0f3b70eac0ca840b1daf0a66927aebc578eaf6541c4d. Docker API inspection was unavailable in this environment. Browser evidence: /tmp/dldws001-ui-alignment-20261022/evidence/browser-fullpage-results.json, desktop-fullpage.png, mobile-fullpage.png. Whitespace check emitted no diagnostics.

IMAGE_BUILD=NOT_RUN; PRODUCTION_DEPLOYMENT=NOT_RUN; PRODUCTION_RESTART=NOT_RUN. The isolated candidate is not published as product code.

NEXT: review the isolated templates/index.html candidate; any image rebuild or production rollout requires a separate approval.

## SEPARATE APPROVED EXECUTION — UI alignment overlay build and Downloader-only production deployment (2026-10-22)

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval for one overlay image build from the isolated UI-alignment candidate and, only if every production safety gate passes, replacement of the Downloader container only.
> TASK_ID: DLDWS-001
> STATUS: IN_PROGRESS
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
CANONICAL_BASE: teddy-subtitle-stage11 at 0352f6785b0dc978f29b4aeace8980fba4ad4cf1
AFFECTED_WORKSTREAMS: downloader,discovery-writer-safety
PRODUCTION_TARGET: missav-dlp-web Downloader container only

### AUTHORIZED_SCOPE
- Use only /tmp/dldws001-ui-alignment-20261022/templates/index.html with SHA-256 4d379e37c76e25781ea4eda8d169af5f24d70a4d53ef74808dc088c37b85766f as the sole overlay file.
- Build one new overlay image using parent image sha256:14f8c831d692db0a0d4f0f3b70eac0ca840b1daf0a66927aebc578eaf6541c4d; verify image identity and integrity before considering deployment.
- If all current production safety gates pass, replace the Downloader container only, using the existing four Compose files and Gluetun environment file without changing their contents.
- Preserve the existing image, job records, downloaded fragments, and all existing data.
- Keep Writer, Gluetun, and Selkies services unchanged and do not restart or modify them.
- Keep the existing Writer safety defect UNRESOLVED.

### PROHIBITED_SCOPE
No real bulk retry or new download; no data cleanup or modification; no Writer/Gluetun/Selkies restart or change; no Stage11, NAS, or Jellyfin change; no Compose/environment-file edits; no additional image build or deployment attempt beyond this one approved image and one Downloader replacement; no weakening of any preflight or rollback safety gate.

THIS CODEX EXECUTION: approval registration and remote readback only. Docker build, product-code edit, and production deployment/restart are NOT AUTHORIZED IN THIS EXECUTION.

## SEPARATE APPROVED EXECUTION — one-time operational MP4 recovery from retained fragments (2026-10-22)

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval for a one-time, operator-run recovery of four MP4 files from the already retained and verified TS/HLS fragments; Codex may inspect runtime safety rules and prepare an isolated recovery tool and synthetic tests only.
> TASK_ID: DLDWS-001
> STATUS: IN_PROGRESS
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
CANONICAL_BASE: teddy-subtitle-stage11 at 5c73d284f7c3203f966e07d0d554982f0f98e8d7
AFFECTED_WORKSTREAMS: downloader,discovery-writer-safety
PRODUCTION_IMAGE: sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8
RECOVERY_TARGETS: four existing ERROR jobs whose named TS and verified HLS fragment sets are present

### AUTHORIZED_SCOPE
- Inspect the actual deployed runtime files and current MP4 locking, space reservation, and validation rules; do not infer runtime behavior from GitHub source alone.
- Prepare an isolated one-time recovery utility under /tmp/dldws001-mp4-recovery-20261022/ with separate read-only preflight and explicit execution modes.
- Use only the four already verified filelists and retained fragments; create and validate one new temporary MP4 at a time using stream copy.
- Preserve source TS files, HLS fragment directories, filelists, and task records. Finalize only a validated MP4 when its destination is absent, using atomic no-clobber semantics.
- If the existing MP4 serialization lock cannot be shared, active downloads/MP4 work cannot be excluded, or current reserved-space checks cannot be proven, stop without creating output.
- Do not mark application tasks complete unless an existing safe state-update path is identified; report any required state reconciliation separately.
- The actual production recovery command is to be run by the user from root@downloader. Codex must not execute against production.

### PROHIBITED_SCOPE
No source-fragment, filelist, task-record, or existing-output deletion/overwrite; no new download or retry; no disabling or weakening MP4 safety, locks, or storage reservations; no Docker build/deployment/restart; no Writer, Gluetun, Selkies, Stage11, NAS, or Jellyfin change. The existing Writer safety defect remains UNRESOLVED. This approval is distinct from the prior image build/deployment approval and authorizes no container lifecycle action.

THIS CODEX EXECUTION: approval recording/readback, runtime safety analysis, isolated recovery-tool implementation, and offline synthetic tests only. No production preflight execution that mutates state, no MP4 generation in /downloads, and no production task-state change.


## SEPARATE APPROVED EXECUTION — legacy HLS MP4 recovery compatibility mode (2026-10-22)

APPROVAL_DATE: 2026-10-22
AUTHORIZATION: Explicit user approval for an isolated legacy recovery mode, synthetic validation, and operator-ready CT108 commands within the previously approved one-time recovery of four MP4s.
> TASK_ID: DLDWS-001
> STATUS: IN_PROGRESS
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
CANONICAL_BASE: teddy-subtitle-stage11 at d76982afc705087096721f568b361b0d3fd2c861
PRODUCTION_IMAGE: sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8

### AUTHORIZED_SCOPE
- Prepare a separate isolated copy of the existing one-time MP4 recovery candidate with an explicit legacy-evidence mode. Preserve the existing manifest-backed mode and its validation unchanged.
- For legacy jobs, validate task UUID and ERROR state, the UUID-derived .parts directory, explicit source TS mapping, existing filelist order, contiguous zero-based fragment indices, regular non-symlink files, sizes, and contemporaneous SHA-256 values; validate source media streams and duration.
- State clearly that current SHA-256 values establish only the present inspection baseline and later non-change checks, not download-time provenance. Never create or write a synthetic resume-plan.json or fake task metadata.
- Preserve the existing runtime's per-task claim locks, global RemuxTransaction MP4 lock, storage reservation/free-space/inode checks, active-work exclusion, source rechecks, and atomic no-clobber finalization.
- Prepare synthetic tests for valid legacy input and rejection of missing/changed fragments, filelist mismatch, active locks/work, insufficient capacity, task-state changes, symlinks, destination collisions, FFmpeg failure, and stop-after-partial-success.
- Provide exact operator commands for target auto-mapping, read-only preflight, preflight-gated explicit execution, and post-run read-only verification on CT108.

### PROHIBITED_SCOPE
No production recovery execution by Codex; no production MP4 generation during tests; no changes to task records, source TS/fragments/filelists, or existing outputs; no downloads/retries, Docker lifecycle/build/deployment, Writer/Gluetun/Selkies/Stage11/NAS/Jellyfin changes, or weakening of existing safety checks. Only synthetic fixtures may be changed.

### ACCEPTANCE_CRITERIA
- Legacy mode is separate and opt-in; normal manifest validation is not relaxed.
- The legacy evidence limitation is explicit and current hashes are not represented as historical provenance.
- All required synthetic scenarios pass, including preserving source/task bytes and stopping after a later item fails.
- Operator commands derive targets from read-only task state and require a successful fresh preflight artifact before execution; any runtime identity, lock, work-state, storage, or provenance precondition not verifiable on CT108 fails closed.
- Codex performs no operation against /downloads and no production recovery.

## EXECUTION RESULT — legacy HLS MP4 recovery mode (2026-10-22)

LEGACY_MODE=PASS_SYNTHETIC
CANDIDATE=/tmp/dldws001-mp4-recovery-legacy-20261022
RECOVERY_TOOL_SHA256=8cc90a8247da0320c9269acf519331748b5f4ddd18685977f2f3dea33f95e5ff
RUN_WRAPPER_SHA256=5a686162cfc903459620042acd39ecab40641df7ce90421069461b27875b811b
TESTS=PASS; Python 3.10.22 suite 35/35 and wrapper mock guards 3/3
STATIC_CHECKS=PASS; Python compile, shell syntax, and help
PRODUCTION_PREFLIGHT=NOT_RUN
PRODUCTION_RECOVERY=NOT_RUN
PRODUCTION_CHANGES_BY_CODEX=NONE
REAL_FFMPEG_MEDIA_CHECK=NOT_RUN; ffmpeg/ffprobe unavailable in Codex environment
LIVE_IMAGE_AND_RUNTIME=NOT_RUN; CT108 wrapper/tool must match the pinned image and all five runtime fingerprints or fail closed
WRITER_SAFETY_ISSUE=UNRESOLVED
CANONICAL_PRODUCT_CODE_PUBLISHED=NO

The explicit legacy mode preserves strict manifest-mode validation. Its source/fragment SHA-256 values are inspection-time baselines only, not download-time provenance. It keeps the existing task claim, global RemuxTransaction lock, free-space/inode reservation, active-work checks, and atomic no-clobber publication. All synthetic tests use fake media runners; no /downloads path or production FFmpeg was used.

Operator sequence (only after copying the pinned tool and wrapper to CT108 and verifying both hashes):
1. `./run-on-downloader.sh preflight --evidence-mode legacy --auto-targets`
2. Only after JSON `result=PREFLIGHT_PASS`, review the four exact mappings and pass its `preflight_id` once to `./run-on-downloader.sh execute --evidence-mode legacy --auto-targets --preflight-id '<PREFLIGHT_ID>' --confirm DLDWS-001-MP4-RECOVERY-20261022`.
3. Only after `RECOVERY_COMPLETE`, run `./run-on-downloader.sh postcheck --evidence-mode legacy --auto-targets --preflight-id '<PREFLIGHT_ID>'`.

The detailed gates and full commands are in the isolated candidate README. No retry, new preflight workaround, or source/task mutation is authorized if a gate fails.


## EXECUTION RESULT — DLDWS-001 legacy MP4 automatic mapping correction (2026-10-22)

This is a follow-up bug fix within the already approved one-time legacy MP4 recovery scope. It covered isolated candidate changes and synthetic tests only; no production recovery was run.

- MAPPING_FIX=PASS. A 60-character title ending in a space before `.ts` is preserved and accepted while path separators, control characters, malformed legacy names, symlinks, and duplicate media IDs remain rejected. Four failed task UUIDs are mapped by URL media ID, UUID parts folder, recorded error path, and `filename` when present. A fifth top-level TS is excluded only when it has a unique safe ID and conflicts with none of the four targets; it is left untouched.
- FULL_PREFLIGHT_TEST=PASS. The observed-shape synthetic fixture ran the complete legacy `build_preflight` path with four targets, the trailing-space title, and an unrelated fifth TS.
- SAFETY_REGRESSION=PASS. Python 3.10.22 suite 43/43 and wrapper mock 3/3 passed. Coverage retains duplicate/ambiguous IDs, unsafe names, error-path mismatch/traversal, filename mismatch, symlink, missing/tampered fragments and filelists, active locks, space/inode shortage, destination collision, FFmpeg failure, and partial-stop checks. Strict manifest mode and shared MP4 locks, task claims, reservations, no-clobber publication, and source/task preservation were not changed.
- Candidate: `/tmp/dldws001-mp4-recovery-legacy-20261022`; evidence: `evidence/mapping-fix-20261022/`.
- `recover_mp4.py` SHA-256: `e77fb6b6903ffac93440f8c3512641b095c141757884e4c51fc50ac9171f43d9`.
- `run-on-downloader.sh` SHA-256: `afc7f260a9dc146fb7fef5b2e581c0b17d526334cfa71ad59cee792ad887cad9`; its pinned tool SHA matches the script above.
- PRODUCTION_UNCHANGED=YES; Codex did not access operational download data or run CT108 preflight, execute, or postcheck. No MP4 was created. Docker, container, service, Writer, and task data were not changed. Writer safety remains UNRESOLVED.
- Canonical product code was not changed or published. CT108 operator action remains: transfer the two pinned files, verify both hashes, run the documented legacy preflight, and proceed only if it returns `PREFLIGHT_PASS` with the expected four mappings.


## EXECUTION RESULT — DLDWS-001 legacy MP4 status truncation compatibility (2026-10-22)

AUTHORIZATION: Follow-up bug fix within the existing approved one-time legacy MP4 recovery. Isolated tool changes and synthetic validation only; no new design or production execution was introduced.

- ERROR_PATH_FIX=PASS. The pinned runtime snapshot `parent-image-files/teddy_entrypoint.py` records `status = prefix + str(exc)[:100]` and `last_error_detail = str(exc)[:1000]`. The test exercises the exact extracted recording assignments with a fake core. This source check is not a new live CT108 inspection.
- Only a known runtime status prefix, consistent error kind, and exact message equality with `last_error_detail[:100]` permit the truncated duplicate status to defer to the full detailed record. The detailed record must contain a complete target-validated path. Contradictory status/detail, wrong cut length, missing/incomplete detail, the potentially clipped 1,000-character detail limit, unknown status formats, and unsafe other error fields remain blocked.
- FULL_PREFLIGHT_TEST=PASS_SYNTHETIC. A single synthetic fixture includes four failed UUID targets, status lengths 105/111/117 characters, full detailed errors, Korean filenames, a 60-character title ending in a space, and the unrelated fifth TS. It completes legacy preflight without changing source/task bytes; the fifth TS stays untouched.
- SAFETY_REGRESSION=PASS. Python 3.10.22 recovery suite 78/78 and wrapper mock 3/3 passed. The same fixture also runs existing active-lock, storage/inode, source-change, symlink, filelist, no-clobber, FFmpeg-failure, partial-stop, mock-execute, and postcheck cases. The original manifest-mode tests remain included and PASS.
- Existing functions other than `_legacy_error_path_values` are AST-identical to the prior candidate; `_legacy_status_duplicates_full_detail` is the only added tool function. Global MP4/task locks, space reservation, no-clobber publication, manifest-mode validation, and the four-of-five TS mapping are unchanged.
- Candidate: `/tmp/dldws001-mp4-recovery-legacy-20261022`. Evidence: `evidence/status-truncation-20261022-xi1bi5vx/`, including the preserved pre-fix failure, before snapshots, final tests, static checks, and code diffs.
- `recover_mp4.py` SHA-256: `fe6a7ef2fa31737aa459969be87fd607feaeaf004dc1c1eb54fd4dec576df563`.
- `run-on-downloader.sh` SHA-256: `55b1c2066a90035bf7fc3397df794dd97f61660e7d0e2df475dc8cc778ff74c3`. Its pinned tool SHA and the README verification commands match these artifacts.
- PRODUCTION_UNCHANGED=YES. Codex ran no operational preflight, MP4 generation/recovery, download, Docker lifecycle/build/deployment, or operational data/service change. Media tests use fake runners and synthetic data only. Writer safety remains UNRESOLVED; canonical product code was not published.

Operator next action remains the approved CT108 sequence in the candidate README: verify the two updated hashes, run legacy automatic-target preflight, review its four mappings, and execute only after a fresh `PREFLIGHT_PASS`; postcheck follows successful completion. Synthetic PASS does not claim operational preflight or recovery PASS.


## EXECUTION RESULT — DLDWS-001 legacy MP4 duration mismatch review (2026-10-22)

AUTHORIZATION: User-approved isolated failure analysis, legacy-only validation design/candidate and synthetic tests. No operational preflight/execute retry is authorized; prior failed receipt must not be reused.

- DURATION_ROOT_CAUSE=PARTIALLY_CONFIRMED. `_validate_one_legacy` stores retained-TS ffprobe duration; both execute and postcheck pass it to `_validate_output`. Its max(5 seconds, 2%) comparison runs before full output decode. Operator evidence is TS=4644.021334 seconds and concat stream-copy null out_time=9092.295789 seconds, exit 0; actual temporary MP4 duration is unknown. Partial TS versus HLS timestamp discontinuity remains INCOMPLETE. No out_time was treated as complete media duration.
- VALIDATION_DESIGN=BLOCKED_FOR_EXECUTABLE_INTEGRATION. A conservative isolated model compares independently decoded HLS/MP4 stream content, counts and normalized rational timelines; it rejects gaps/resets/overlaps, missing streams, changed content, early EOF and A/V offset changes. It is not a media collector, not a trusted JSON proof interface, and is NOT connected to recovery execution. A bounded collector, codec/audio-framing/time-base handling and actual synthetic TS/H.264/AAC/MP4 evidence remain unverified. Existing duration checks were not removed or widened.
- SYNTHETIC_TESTS=PASS_SCOPED: Python 3.10 model 12/12 and existing recovery regression 78/78. Existing manifest, fragment mutation/missing, locks, reservation, no-clobber, packet failure, partial-stop and postcheck tests pass with fake media runners. REAL_MEDIA_VALIDATION=NOT_RUN. Full ffmpeg/ffprobe unavailable; existing Playwright ffmpeg lacks required media support. This is not an operational recovery PASS.
- Candidate/evidence: `/tmp/dldws001-mp4-duration-review-20261022/` (`ANALYSIS.md`, `validation_model.py`, `test_validation_model.py`, `model-tests.txt`, `existing-regression.txt`). Existing recover_mp4.py remains SHA-256 `fe6a7ef2fa31737aa459969be87fd607feaeaf004dc1c1eb54fd4dec576df563`; wrapper remains `55b1c2066a90035bf7fc3397df794dd97f61660e7d0e2df475dc8cc778ff74c3`.
- ORIGINAL_SAFETY=UNCHANGED; PRODUCTION_UNCHANGED=YES; RETRY_AUTHORIZATION_REQUIRED=YES. No production preflight/execute/postcheck, media creation, source/task edit, Docker/service operation or canonical product-code publication. Writer safety remains UNRESOLVED.
- Required operational read-only evidence remains NOT_RUN: failed receipt and used/result sidecars; committed-output status; owned temporary-directory residue; FFmpeg child processes; existing MP4/task lock holders; storage reservations; original-file preservation and available space. Code cleanup paths do not prove actual cleanup. Do not delete receipts/locks/reservations or use mutating runtime helpers for inspection.

NEXT: establish and verify the independent media-evidence collector in an isolated capable environment before an executable patch. No retry or new preflight workaround is authorized by these test results; separate explicit operational retry approval and cleanup evidence are required.


## SEPARATE APPROVED EXECUTION — real FFmpeg HLS/MP4 equivalence validation (2026-10-22)

> TASK_ID: DLDWS-001
> STATUS: IN_PROGRESS
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety

User authorizes preparing an isolated functioning FFmpeg/ffprobe environment, generating real synthetic H.264/AAC TS fragments and MP4, validating content/count/timeline/full-decode equivalence with bounded resources, and preparing a legacy-only recovery patch candidate only after real-media tests pass. Preserve manifest-mode behavior, all original locks/reservations/no-clobber/input rechecks, existing candidates/evidence and source data. Provide separate CT108 read-only evidence and failed-run residual/lock/reservation/receipt inspection procedures. No CT108 preflight/execute retry, old receipt reuse, operational MP4 creation, source/task mutation, Docker lifecycle/build/deployment, Writer/Stage11/NAS or other-service change is authorized. Isolated test success is not retry authorization or operational recovery PASS.


## EXECUTION RESULT — real FFmpeg HLS/MP4 equivalence validator (2026-10-22)

> TASK_ID: DLDWS-001; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety. This is the authorized isolated media-validation follow-up. It authorizes no operational recovery retry or receipt reuse.

- REAL_FFMPEG_TEST=PASS. FFmpeg and ffprobe 7.1.5-0+deb13u1 were extracted under `/tmp/dldws001-real-media-20261022/sysroot/` from official Debian packages with signed-index/package SHA verification; no system installation, production image or runtime environment change. Obsolete-index/package download failures and corrected tool preparation provenance remain in evidence.
- INPUT_OUTPUT_EQUIVALENCE=PASS_TESTED_FORMATS. Eighteen actual generated H.264/yuv420p + AAC scenarios passed (48kHz mono; 44.1/48kHz stereo). The bounded validator compares full decoded video/audio content, frame/PCM byte-sample quantities, packet counts, normalized timelines, A/V relative start, output decoded span/container duration and full decode success. The retained TS duration and progress out_time are not output-completeness references. Partial retained TS with complete HLS is a tested success; missing/duplicate segments, changed video/audio, shifted A/V, early EOF and truncated output are tested rejections.
- TIMELINE_DISCONTINUITY_TEST=PASS. B-frame presentation reordering, an identical common origin shift and validated per-fragment reset/concat boundary padding do not automatically fail. Concat boundary metadata distinguishes these from internal DTS gap/reset/backwards behavior, which remains blocked. Decoded relative timelines must match exactly; only actual MP4 movie-time quantization plus single stream ticks accounts for A/V origin rounding. No broad duration tolerance was added.
- RECOVERY_PATCH_READY=PASS_ISOLATED_CANDIDATE_ONLY. `/tmp/dldws001-mp4-recovery-media-20261022/` embeds the validated collector into a single streamed tool. Legacy preflight binds HLS reference evidence in receipt schema 2; execute and postcheck independently validate output against it. Existing manifest validators, original `_validate_output`, source checks, shared MP4/task locks, space/inode checks/reservations and no-clobber helpers are AST-unchanged. The original transaction/publication flow remains; validator selection changes for legacy only.
- Additional actual-media integration completed four sequential synthetic ERROR-job MP4s and postcheck, preserving Korean/trailing-space names and an unrelated fifth TS. A separate short-output run failed before publication, preserved sources/tasks, cleaned its own temp, released locks/reservations and rejected receipt replay; postcheck rejected output mutation. Five integration assertions passed. Existing mocked gate suite 78/78 and static/read-only tests 7/7 also passed; mocked media boundaries are explicitly distinguished from real media tests.
- Resource boundary: incremental 32KiB record parsing, 64KiB stream metadata, 1MiB hashing chunks, capped 100,000-fragment identity sets, no full packet/frame logs, 2GiB per-media-child address space, bounded execution and owned child-process cleanup. FFmpeg decoding uses one codec thread. Unsupported codec/stream/pixel/timebase/framing or uncertain continuity fails closed. Actual CT108 inputs and broader media formats remain unverified; equivalence to retained fragments does not establish historical download completeness.
- CT108_EVIDENCE_REQUIRED=YES_NOT_RUN. `/tmp/dldws001-real-media-20261022/collect_ct108_readonly.py` provides inventory and optional `--scan-media` procedures using only existing container tools and fixed image/container identity. It writes reports to stdout and never calls recovery preflight/execute/postcheck, creates MP4/receipt/lock/reservation, or starts workers. Real generated-media fixture testing confirms all four read-only scans and original-byte preservation.
- FAILED_EXECUTION_CLEANUP_CHECK=PREPARED_OPERATIONAL_NOT_RUN. Inventory covers old receipt/used/result status, committed/final-output presence, owned temp metadata, existing lock/reservation observations and media processes. Kernel lock visibility is namespace-limited; absence is not a lock-release proof. No residual data is deleted. Actual operational cleanup and TS-partial-versus-HLS-timeline diagnosis remain UNKNOWN pending operator evidence.
- New tool SHA-256: `27b8d181b8201c50ccc876b7d9652ce6b33adb63039468643c5347b732fd9528`; blocked wrapper SHA-256: `abfe7c334f0dd44d78fabf0ccda2231642d2878d4c6323799d659a45df618200`. Standalone validator SHA-256: `de4a5dc3a42edf761ed2ef89bc6c1177f07645914ab6fd0e50c38ad80b15fd5f`; read-only collector SHA-256: `abc60b4634417342b42eeb07e9125b67691646271c5fd4c61109a8f459f734c4`.
- Evidence and exact operator read-only commands: `/tmp/dldws001-real-media-20261022/README.md`, `SHA256SUMS`, `evidence/real-media-results.json`, `real-recovery-integration.json`, `ast-safety-comparison.json`, `static-readonly-final7.log`, `readonly-final-focused.log` and tool provenance logs. Original analysis/recovery candidates and failed-run evidence are preserved.
- PRODUCTION_UNCHANGED=YES; PRODUCTION_PREFLIGHT/EXECUTE/POSTCHECK=NOT_RUN; CANONICAL_PRODUCT_CODE=NOT_PUBLISHED; WRITER_SAFETY_ISSUE=UNRESOLVED. The candidate operational wrapper/CLI and `/downloads` execute are explicitly blocked. Synthetic success is not operational retry approval; the old preflight ID is never reusable.

NEXT: operator collects the documented CT108 read-only inventory and media evidence, including failed-run cleanup state. Actual recovery retry requires a separate explicit approval and review of that evidence before any operational guard is released.


## SEPARATE APPROVED EXECUTION — GANA-3223 HLS local-result collection fix (2026-10-22)

> TASK_ID: DLDWS-001
> STATUS: IN_PROGRESS
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety

AUTHORIZATION: User-approved isolated implementation and regression tests for the reported custom-HLS post-processing bug. This approval does not authorize production code/data changes, Docker build/deployment, download/retry, or recovery of GANA-3223 or any other task.

LIVE_RUNTIME_EVIDENCE: Read-only inspection confirmed container ID 9a5b729335bfd20460bea2e02e1f8a36b6c057c2111ec84fc06f1a33718a5f00, image sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8, state running. The live container source files were copied read-only to a restricted /tmp snapshot. SHA-256 values: teddy_mp4_queue.py 85e8078c9aa6f27f3ceae13f9202617d14133fa83a1e3cf06687b558e13a1767; teddy_entrypoint.py 2ae993695eaacc6dfbf60867996f3b83a914ca3d16211af927b1a6ce14567260; teddy_bootstrap.py b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3; teddy_download_safety.py 1ca4da68cb7689f0dab8343f6b1224f71fb94278640685024398bb5b080d9112.

APPROVED_SCOPE:
- Preserve the live-runtime baseline and existing candidate/evidence.
- In a new isolated /tmp candidate, make the smallest change needed so HLS result collection does not scan or require the yt-dlp-only home directory. HLS may attach only the verified main queue output and any explicitly validated, HLS-approved auxiliary output; no yt-dlp directory artifacts are implicitly included.
- Preserve yt-dlp home/temp scanning and the existing failure behavior when required yt-dlp output is absent or unsafe.
- Exercise normal HLS completion, output-ready restart/replay, pause/cancel/failure paths, path/symlink/collision protections, yt-dlp behavior, and existing MP4 lock/reservation/no-clobber regressions with synthetic data.
- Preserve file ownership/SHA/final-storage/task-state ordering and existing source/fragment retention.

PROHIBITED_SCOPE:
- No production container, image, task, file, result MP4, TS/HLS fragment, filelist, or settings modification; no production download, retry, remux, publish, or cleanup.
- No Docker build/deployment/restart; no Writer, Stage11, Gluetun, Selkies, NAS/Jellyfin changes; no canonical product-code publication.
- Do not weaken yt-dlp validation, path/symlink checks, output ownership/hash validation, MP4 global/task locks, space reservations, collision/no-clobber handling, or existing queue/restart/cancel behavior.

ACCEPTANCE_CRITERIA:
- HLS with a valid queued result succeeds when its yt-dlp home directory is absent; missing/unsafe HLS output still fails closed.
- yt-dlp continues to collect its home outputs and fails closed on missing, unreadable, symlinked, or out-of-root required paths.
- HLS, yt-dlp, restart/replay, pause/cancel/error and publication handoff are exercised without production data.
- Existing lock, reservation, no-clobber, source/task preservation tests remain passing.
- Report the exact changed candidate files and hashes; production remains unchanged.

NEXT_DECISION: Review the isolated candidate and tests. Any production image rebuild or deployment requires separate authorization.


## EXECUTION RESULT — DLDWS-001 GANA-3223 HLS post-processing fix (2026-10-22)

AUTHORIZATION: User-approved isolated code correction and synthetic regression tests. No operational deployment or task recovery.

- ROOT_CAUSE=CONFIRMED from a read-only snapshot of the actual running container image sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8. _complete_job() routed both HLS and yt-dlp through _local_outputs(), which unconditionally scanned .<task_id>.ytdlp-home; the HLS queue has a validated main MP4 but does not create that yt-dlp directory. This explains the reported ENOENT path. The one-time MP4 recovery was not identified as the cause.
- HLS_FIX=PASS_IN_ISOLATED_CANDIDATE. _local_outputs() now branches on explicit result kind: HLS accepts the validated main output without scanning yt-dlp home and rejects unapproved auxiliary paths; yt-dlp keeps its home/sidecar collection and fails closed for missing, unreadable, symlinked, or unsafe paths. _complete_job() validates and propagates only hls / ytdlp.
- YTDLP_REGRESSION=PASS. Existing collection/filtering and required-home failure behavior are exercised and retained.
- SAFETY_TESTS=PASS. Offline smoke passed 9 existing groups plus 4 new HLS result groups. Coverage includes HLS replay without yt-dlp home, missing/tampered/symlinked/escaped/colliding/unsupported auxiliary outputs, pause/cancel/replay preservation, and strict yt-dlp behavior. AST/diff checks passed; only _local_outputs, _store_local_result, and _complete_job differ in the runtime file. Other extracted runtime files match the read-only snapshot hashes.
- Test environment was Python 3.13.5. External yt_dlp and teddy_hls_transport imports were stubbed for offline-only tests; the real production queue source and synthetic filesystem fixtures were exercised. This is not a real download or production integration test.
- Candidate and evidence: /tmp/dldws001-gana3223-hls-result-fix-20261022/; full output: evidence/hls-result-fix-final-20261022/full-smoke.log; validation record: evidence/hls-result-fix-final-20261022/final-validation.json.
- Changed candidate runtime file SHA-256: teddy_mp4_queue.py = 593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730. Test file SHA-256: teddy_mp4_queue_smoke.py = b0341d26b96c9b242817bf8f3409ae9f7cd09609a8e6aa0d5e46c3a9f4f20199.
- PRODUCTION_UNCHANGED=YES. No production files, tasks, MP4s, TS/HLS fragments, settings, services, container lifecycle, or image were modified. No actual download/retry, Docker build/deployment, or canonical product-code publication occurred.

NEXT: review the isolated candidate; any image build and production rollout requires separate authorization.


## SEPARATE APPROVED EXECUTION — GANA-3223 HLS result fix overlay build and Downloader-only deployment (2026-10-22)

> TASK_ID: DLDWS-001
> STATUS: IN_PROGRESS
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety
AUTHORIZATION: Explicit user approval dated 2026-10-22; authorization-time canonical HEAD cabec2a9ca8f9578f6009f051183f12d1a33386d.

AUTHORIZED_SCOPE:
- Verify the actual current Docker engine, running Downloader identity, image/runtime fingerprints, existing Compose configuration, backups, data, active-work and rollback conditions read-only.
- Build one isolated minimal overlay using exact parent image sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8. Replace only /app/teddy_mp4_queue.py with the approved candidate SHA-256 593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730 from /tmp/dldws001-gana3223-hls-result-fix-20261022/.
- Validate the final image's HLS/yt-dlp result handling, unchanged runtime files and existing safety protections using isolated synthetic tests.
- Only if every current protection gate passes, replace the missav-dlp-web service alone using the verified existing Compose/image-only procedure; preserve all other settings, dependencies, data and old image. Safe Downloader-only rollback is authorized if required and data compatibility is established.
- Record actual outcomes in both ACTIVE_WORK files and CURRENT_HANDOFF.md with remote readback. Prepare /tmp/TEDDY_DOWNLOADER_UNIFIED_NEXT_CHAT_HANDOFF_20261022_AFTER_DEPLOY.md for the next conversation.

PROHIBITED_SCOPE:
- No real download or failed-job retry, no GANA-3223 state repair, no original MP4/TS/HLS/filelist/task cleanup or overwrite.
- No Writer, Gluetun, Selkies, Stage11 S11-WX011, NAS/Jellyfin change or restart; no protected dirty-worktree/candidate modification; no canonical product-code publication.
- Do not bypass Docker access restrictions, missing backup evidence, active-work risks, lock/reservation/no-clobber/retry guards or any unknown required gate. Stop and report BLOCKED if required evidence cannot be established.
- This record authorizes Downloader operations only; Discovery Writer Safety participates for shared-task traceability and preservation, not Writer implementation or operation. Existing Writer safety issue remains UNRESOLVED.
- No legacy MP4 recovery reexecution or old receipt reuse. Handoff NEXT text is never new authorization.

ACCEPTANCE: Report actual build/image/runtime/smoke/deployment/health/data/other-service/rollback evidence separately. A synthetic PASS is not operational download PASS. Complete the unified handoff even if deployment is BLOCKED.


## EXECUTION RESULT — GANA-3223 HLS overlay build/deployment BLOCKED (2026-10-22)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- Approval was identically registered and read back at 2908594f21b00589bb63f82a1ab557d5c0d2732b. Candidate teddy_mp4_queue.py SHA-256 matched 593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730.
- BUILD=NOT_RUN; DEPLOY=NOT_RUN; FINAL_IMAGE_SMOKE=NOT_RUN; NEW_IMAGE=NONE. A read-only Docker inspect failed with permission denied at unix:///var/run/docker.sock. No privilege escalation, alternate Docker endpoint, socket permission change or operational command was attempted.
- A separate safety blocker was found in read-only host work data: five ERROR tasks, max_concurrent=4; GANA task remains failed without local result, but its valid sealed queue job is output_ready and references a regular 2,353,735,715-byte output. Current Docker mount identity could not be reverified, so host-path evidence is not a fresh live-container identity proof.
- Actual unchanged _recover() and _eligible_job() were exercised in a temporary synthetic ERROR/output_ready fixture: startup changed status to MP4 waiting, saved task state once, and made one job eligible. No worker, remux or publication ran. Thus restarting the Downloader can itself violate the explicit no-GANA-state-change boundary. DEPLOYMENT_GATE=BLOCKED_GANA_STARTUP_REPLAY independently of Docker access. No source/hash/state bypass was introduced.
- Existing PVE data.tar is not visible at its host mount path in CT108; fresh trusted backup/source-manifest evidence is unavailable. Live Compose labels/config, current work/lock/retry idleness, dependency state and rollback compatibility remain INCOMPLETE. Historical deploy/rollback scripts pin obsolete 83322e/14f8c8 images and exactly four tasks; they were preserved and must not run unchanged.
- Prior offline smoke 13 groups PASS is reused; it used external import stubs and is not final-image or real-download verification. Current three small task/settings/GANA-job file hashes were equal before/after this investigation. Full fragment content hashes and production health were not retested.
- PRODUCTION_WRITES=NONE; CONTAINER_SERVICE_LIFECYCLE=NOT_RUN; ROLLBACK=NOT_RUN; CANONICAL_PRODUCT_CODE=NOT_PUBLISHED. Writer/Gluetun/Selkies/Stage11/NAS/Jellyfin and previous candidates/evidence were not changed. Writer safety issue remains UNRESOLVED. This Writer workstream record is shared-task coordination only.
- Evidence: /tmp/dldws001-hls-deploy-20261022.0P7fvZWM/execution-result.json, current-readonly-snapshot.json, state-readback.json, gana-startup-replay-synthetic.json and docker-access.txt.
- Unified next-chat handoff: /tmp/TEDDY_DOWNLOADER_UNIFIED_NEXT_CHAT_HANDOFF_20261022_AFTER_DEPLOY.md, finalized with the result commit readback SHA. Canonical CURRENT_HANDOFF includes the integrated state, blockers, legacy recovery and Stage11 scope.

NEXT: resolve the GANA startup-replay authorization/safety conflict and obtain fresh trusted Docker/backup/config/idle/rollback evidence before any operational action. Do not mutate GANA state, retry legacy recovery, reuse receipts, or treat historical NEXT text as approval.


## SEPARATE APPROVED EXECUTION — MP4 startup recovery safety implementation (2026-10-22)

> TASK_ID: DLDWS-001
> STATUS: IN_PROGRESS
> CONTRACT_VERSION: 1.0.0
> REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety

USER_APPROVED_POLICY: Preserve explicitly failed MP4 jobs until the user explicitly retries; automatically resume only verifiably interrupted, normally incomplete work.

AUTHORIZED_SCOPE:
- Inspect the preserved actual runtime, startup/load/recovery/selection/execution/result/publication boundaries and existing evidence read-only.
- Prepare a NEW isolated candidate, preserving the prior HLS result fix candidate and its teddy_mp4_queue.py SHA-256 593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730.
- Implement the approved general policy without UUID/title-specific exceptions. Preserve explicit failures, ambiguous legacy records, source/output/queue hashes, normal consistent interruption resume, HLS/yt-dlp behavior and existing locks/reservations/no-clobber/retry safety.
- Use only synthetic temporary tasks and files for focused startup/repeated-startup, explicit-failure/ambiguity/paused/cancelled, execution/result/publication boundary, lock/reservation and HLS/yt-dlp regressions.
- Record candidate files, exact hashes, test outcomes and limitations. Only approval/result governance and handoff documentation may be published; product code remains isolated.

PROHIBITED_SCOPE:
- No Docker build/deploy/access workaround, container/service restart, operating task/queue/settings mutation, GANA or legacy-four-job recovery/retry, real download/production FFmpeg/NAS publication, source cleanup or receipt reuse.
- No Writer code/socket/systemd change; no Stage11, Gluetun, Selkies, Jellyfin/NAS change; no existing candidate or dirty-worktree overwrite/reset/clean; no canonical product-code commit/push; no weakening/skipping safety tests.
- Discovery Writer Safety records the shared-task authorization only; the implementation is Downloader MP4/startup scope and does not extend the Writer contract.
- Existing Docker access, backup/live-config and Writer safety blockers remain; isolated PASS never authorizes production deployment.

ACCEPTANCE:
- Explicit ERROR/failed jobs remain unchanged and unselected even with output_ready queue records.
- Consistent normal interruption resumes once, without converting real failures or ambiguous history into successful/retryable work.
- Failed-job policy is enforced at startup, selection, execution, result storage and publication boundaries; normal explicit retry remains possible only through its existing authorized path.
- Preserve original data, queue records, HLS result fix, yt-dlp compatibility and MP4 locking/reservation/collision guarantees; report all unverified conditions.

NEXT_CHECKPOINT: Review the isolated implementation and evidence; no build, deployment or operating recovery is authorized by this phase.


## EXECUTION RESULT — MP4 startup recovery safety candidate: INCOMPLETE / focused test FAIL (2026-10-22)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- The user-approved policy was registered identically in both ACTIVE_WORK files and read back at 869aa33e5c4ab3c0f24905d1211182e2db82bda2. Implementation/testing was isolated at /tmp/dldws001-mp4-startup-safety-20261022/. Existing HLS candidate and all previous evidence were preserved.
- IMPLEMENTATION=INCOMPLETE; SYNTHETIC_SMOKE=FAIL. One focused invocation ran 23 unittest methods in 0.721s, reporting failures=3 and errors=23 (includes subtests), exit 1. Per the explicit stop-on-failure instruction, no runtime/test edits or test reruns followed this failure.
- Twenty-three reported errors originate in the synthetic HLS fixture constructor: it writes remux-stage.mp4 before prepare_hls_resume creates the source-plan binding. The unchanged HLS safety guard correctly rejects that non-empty, unbound directory before the intended assertions run.
- The normal yt-dlp queued/running and late-postprocessor-failure assertions also failed. The test invocation mocked _make_ytdlp but did not isolate actual _rehydrate_additional_pps import; yt_dlp is absent in this Python 3.13.5 environment. No rerun/instrumented execution was performed to claim a final product-level outcome.
- Some yt-dlp failure-preservation, unchanged raw MP4 load, incomplete-descriptor hold, final-publication rejection, pre-publication failure and unmarked-queue preservation checks passed. These partial results do not establish GANA/HLS failure preservation, normal-interruption resume, ambiguity handling or overall regression PASS.
- Runtime candidate changes are app.py (MP4-owned load/auto-retry handling and checked persistence option), teddy_mp4_queue.py (non-mutating startup, failure/ambiguity admission at selection/execution/result boundaries and checked explicit retry), and teddy_download_safety.py (shared MP4 hold classification/final publication guard). All remain isolated and unvalidated for deployment.
- Candidate runtime SHA-256: app.py bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3; teddy_mp4_queue.py cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649; teddy_download_safety.py 56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9.
- Evidence: candidate README.md, evidence/startup-recovery-smoke.log and evidence/failure-result.json. The latter records exact hashes of three runtime and three changed/added test-support files, changed functions, partial results and unexecuted coverage. Before snapshots are under before/.
- Full 13-group HLS/yt-dlp regression, existing 12-case offline auth/queue suite, 11-case persistence regression and remaining required lock/reservation/mutation checks were NOT_RUN on this candidate after the failure. Prior candidates' PASS evidence is not transferred.
- Runtime source provenance: queue/safety/entrypoint/bootstrap from the preserved actual read-only live snapshot and HLS candidate; app.py matches the operator-verified 14f8c8 overlay at SHA a906e1013ebb7a0ee70b08b77ec32b7dd4fc99dbf5f4450904418abf2163bca2. Fresh live Docker/runtime identity was not reverified. Raw canonical app.py is not the final patched runtime and canonical root teddy_mp4_queue.py is absent; never overwrite deployed runtime wholesale from old local/canonical raw code.
- PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED; CANONICAL_PRODUCT_CODE=NOT_PUBLISHED. No operating state/source/file/service/Docker operation was performed. Owned synthetic temporary directories were cleaned by their test lifetime; no existing data was deleted.
- This Writer-workstream entry is coordination only. Existing Docker access, backup/source-manifest/live-configuration and Writer safety blockers remain unchanged and UNRESOLVED where previously recorded.

NEXT_CHECKPOINT: correct only the HLS fixture initialization order and test-only yt-dlp import isolation, retaining this failure log and every safety assertion; rerun the same focused suite, then execute the unrun regressions only if it passes. This correction/retest was not performed in this stopped checkpoint. No operational retry or deployment follows from partial results.


## SEPARATE APPROVED CHECKPOINT — focused startup test fixture/import correction (2026-10-22)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.
AUTHORIZATION: Explicit user instruction for focused test recovery; canonical baseline ba1a53a64dc79e867fe13653ef6fee3526b91984.

AUTHORIZED_SCOPE: Correct only the HLS synthetic fixture creation order and test-only external yt-dlp import isolation in /tmp/dldws001-mp4-startup-safety-20261022/. Preserve all existing assertions and add/preserve the negative unbound-precreated-output check. Execute the same tests/startup_recovery_smoke.py suite exactly once after correction; stop immediately on any failure/error. Record test hashes and actual results.
FROZEN_RUNTIME: app.py bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3; teddy_mp4_queue.py cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649; teddy_download_safety.py 56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9.
PROHIBITED: No runtime edits, full regression, Docker/build/deploy/restart, package installation/network test, operating task/queue/settings/media change, GANA/legacy recovery, Writer/Stage11/dependency change, canonical product-code commit/push, prior evidence overwrite or weakened safety assertion. Writer workstream participation is shared-task traceability only.
ACCEPTANCE: One focused result, unchanged runtime hashes and original failure evidence, preserved safety assertions; full regression remains NOT_RUN and deployment gate remains BLOCKED regardless of focused PASS.
NEXT_CHECKPOINT: Full regression requires the next separately scoped checkpoint; no operational action is authorized here.


## EXECUTION RESULT — focused startup fixture/import retest PASS (2026-10-22)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- Narrow test-only authorization was identically registered and remotely read back at 6c98351db922e1ff25394b3a53cb49516e3ee423. The previous failed checkpoint and its evidence remain unchanged; this later result does not rewrite that failure.
- TEST_FIXTURE_CORRECTION=PASS: the HLS fixture now creates its actual source-plan binding before segments, records their actual SHA, revalidates the binding/hash, then creates synthetic remux output. A negative subtest confirms a precreated unbound output is still rejected and its directory/files remain unchanged.
- YTDLP_TEST_ISOLATION=PASS: only external yt_dlp/postprocessor/ffmpeg import modules are scoped into the two existing fake-YDL test contexts. Actual _rehydrate_additional_pps and internal recovery, selection, result and publication checks execute unchanged. Empty external modules expose no fake PP classes; no package installation or network call was used.
- FOCUSED_SMOKE=PASS: exactly one invocation of PYTHONDONTWRITEBYTECODE=1 python3 tests/startup_recovery_smoke.py; Python 3.13.5; 23 unittest methods, failures=0, errors=0, exit=0 (unittest 1.667s). No further suite was executed.
- Tested scope includes explicit HLS/yt-dlp failed-job preservation, verified normal interruption resuming once, repeated recovery without duplicate publication, ambiguous/paused/cancelled holds, late-failure guards at execution/result/publication, source/result mutation rejection, explicit retry ENOSPC preservation and detection of the unsafe baseline recovery mutation. Synthetic task/queue/source/result snapshots are checked by the preserved assertions; this is not production or real-media evidence.
- Only two test files changed: teddy_mp4_queue_smoke.py SHA-256 bca56172e1bd98bfd016cfef043967a4d143fd56691695d0a574fddd0e61a981; tests/startup_recovery_smoke.py SHA-256 77ffda038b0346cd760032aa2ba78ccfd5a345c236a14244e3b7ae9a946b6470.
- RUNTIME_SHA_UNCHANGED=YES: app.py bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3; teddy_mp4_queue.py cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649; teddy_download_safety.py 56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9.
- SAFETY_ASSERTIONS_PRESERVED=YES: AST comparison retains every original assertion and all 23 test method identities; new assertions add negative fixture coverage. Syntax/diff whitespace checks passed. Before snapshots, startup_fixture_support.py, prior failure log/JSON, prior README and original HLS candidate hashes remain unchanged. No owned synthetic test directories remain.
- Evidence: /tmp/dldws001-mp4-startup-safety-20261022/evidence/focused-fixture-retest-91ov7fji/ (result.json, focused-smoke.log, execution.json, attempt.json, pre-run-static.json, test-correction.diff, test-before/ and protected-before/after.json).
- FULL_REGRESSION=NOT_RUN; PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED. No canonical product/test code was published. Existing Docker access, fresh backup/live configuration and unresolved Writer socket safety blockers remain. Writer participation is coordination only; Stage11 and all operating services/data remain untouched.

NEXT_CHECKPOINT: the separately scoped full regression on this frozen runtime candidate: 13-group HLS/yt-dlp smoke, existing auth/queue and persistence regressions, and remaining lock/reservation/concurrency checks with their offline dependency setup. This focused PASS grants no operating recovery/retry/build/deployment permission.


## SEPARATE APPROVED CHECKPOINT — frozen MP4 startup safety full offline regression (2026-10-22)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.
AUTHORIZATION: Explicit user approval for verification only; canonical baseline f89985a0d7d05c8e663af68f939d9695691d9990.
TARGET: /tmp/dldws001-mp4-startup-safety-20261022/. Verify frozen hashes before/after: app.py bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3; teddy_mp4_queue.py cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649; teddy_download_safety.py 56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9; teddy_mp4_queue_smoke.py bca56172e1bd98bfd016cfef043967a4d143fd56691695d0a574fddd0e61a981; tests/startup_recovery_smoke.py 77ffda038b0346cd760032aa2ba78ccfd5a345c236a14244e3b7ae9a946b6470.
AUTHORIZED_SCOPE: Inspect the original commands and offline dependencies; execute each existing suite at most once in order: HLS/yt-dlp 13 groups, auth/queue 12 cases, persistence 11 cases, then existing applicable MP4 lock/reservation/concurrency safety checks. Use only synthetic isolated files and external dependency isolation; never replace product safety checks with mocks. Stop subsequent suites on any failure/error. Missing safe dependencies block execution without install/network workarounds. Record actual counts, gaps, hashes and fresh unique evidence; reuse the prior focused 23/23 PASS without claiming unexecuted coverage.
PROHIBITED: No frozen runtime/test edits, package installation, real download or operating media/task/queue/settings access as fixtures, GANA/legacy reprocessing, Docker access changes/build/deploy/restart, Writer/Stage11/Gluetun/Selkies/Jellyfin/NAS changes, old candidate/evidence overwrite, weakened assertions or canonical product/test publication.
ACCEPTANCE: Report actual per-suite outcomes and coverage gaps, unchanged runtime/tests and preserved history. Only approval/result documentation may be published. Writer participation is shared-task traceability only. Docker access, fresh backup/live configuration and Writer safety blockers remain; DEPLOYMENT_GATE=BLOCKED regardless of offline results.
NEXT_CHECKPOINT: Review the actual regression outcome; no production action follows from a technical PASS.


## EXECUTION RESULT — frozen MP4 startup full regression stopped on caught test-harness error (2026-10-22)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- Full offline verification approval was identically registered in both ACTIVE_WORK files and remotely read back at 519ec0d70e7b7315d9f37dfeebd0a4fc91aff846. Frozen runtime/test hashes and prior evidence matched before execution. No runtime or test code was edited.
- FULL_REGRESSION=FAIL; HLS_YTDLP_13_GROUPS=PASS; AUTH_QUEUE_12_CASES=FAIL (invalid automatic-retry coverage); PERSISTENCE_11_CASES=NOT_RUN; LOCK_RESERVATION_CONCURRENCY=INCOMPLETE; DEPLOYMENT_GATE=BLOCKED.
- Suite 1: exactly one existing invocation of PYTHONDONTWRITEBYTECODE=1 python3 run_smoke_with_external_stubs.py from the frozen candidate. All 13 groups passed, failed=0, errors=0, exit=0, Python 3.13.5. Existing external yt-dlp/transport stubs, synthetic files and an isolated Python remux-child stand-in were reused; no real download/operating FFmpeg/network was run.
- Suite 2: exactly one invocation of unchanged legacy tests/offline_tests.py using the existing /tmp/dl001-py310-testenv-20261019/bin/python (3.10.22; Flask 3.1.3; Werkzeug 3.1.9). Byte-identical test copies and the existing OVERLAY_TEST_ROOT/RUNTIME/BASE_MODULES switches routed output to new evidence and main code to the frozen runtime. Formal unittest result: 12 run, 12 passed, 0 failures, 0 errors, exit=0.
- Despite that formal result, the log contains one real caught execution error: "[자동재시도] 오류: name 'teddy_mp4_queue' is not defined". The original AST test namespace in test_actual_auto_manual_bulk_race omits teddy_mp4_queue and DOWNLOAD_DIR required by frozen app.py:auto_retry_monitor (line 874). The actual monitor catches/logs NameError; another producer still queues the job and the old assertions pass without exercising automatic retry admission. Therefore acceptance FAIL is required; the formal green result is not valid evidence for the intended concurrency property. This is a test-harness compatibility error, not evidence that the complete operating app lacks its imports.
- Stop-on-error was applied after this observation: no persistence suite, supplemental suite, automatic fix or rerun followed. Persistence: 0 run, 0 passed, 0 failures, 0 errors / NOT_RUN. No previous candidate PASS was substituted.
- Current-run positive coverage includes HLS/yt-dlp result and source-plan/SHA/path checks, no-clobber collision protection, pause/cancel behavior, current queue cross-process serialization, global MP4 exclusion and live storage reservation during the synthetic remux child; real Flask auth/CSRF/capacity/inode/fragment assertions also executed.
- SAFETY_COVERAGE_GAPS: automatic/manual/bulk race is unverified due to the caught NameError; 11-case persistence and remaining reservation/ENOSPC/ownership/admission coverage were not run. The legacy auth test's child-lock and baseline hash assertions use the old BASE_CONTEXT, so they cannot be represented as current-runtime proof (suite 1 separately exercises the current queue lock). Its individual MP4 retry test mocks the dispatch target, proving routing only. Prior focused 23/23 failure/ambiguity/late-publication evidence is reused and was not rerun.
- RUNTIME_SHA_UNCHANGED=YES; TEST_SHA_UNCHANGED=YES. Entire recorded candidate/prior HLS candidate/test-input byte inventories match before/after. Existing failure and success logs, before/ snapshots and protected worktrees remain untouched; no owned synthetic test directories remain.
- New evidence: /tmp/dldws001-mp4-startup-safety-20261022/evidence/full-regression-jt5u5cxi/. Contains plans/attempts, hls-ytdlp-13.log, auth-queue-12.log, unchanged legacy test copies, coverage.json, STOP.json, before/after-sha256.json and result.json. result.json SHA-256 af5f571f9992a6c7b19e5863b376df0205cf93617fb0c608b9166d0cff26eff6.
- PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; CANONICAL_PRODUCT_CODE=NOT_PUBLISHED. Only governance/handoff documentation was published. Docker access, current trusted backup, live configuration verification and the unresolved Writer socket safety problem remain independent blockers. Writer participation is shared-task tracking only; operating GANA/legacy tasks, media, dependencies and Stage11 were not touched.

NEXT_CHECKPOINT: separately authorize the minimal test-only AST namespace compatibility correction (also review the same boundary in the unrun persistence suite) and assertions that detect an automatic-producer error/bypass. Preserve frozen product code and this failure evidence; do not repeat or extend operational work.


## SEPARATE APPROVED CHECKPOINT — auth/queue AST test environment repair (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.
AUTHORIZATION: User explicitly approved test-only AST namespace repair and hidden-exception detection, followed by one existing 12-case auth/queue suite invocation; baseline 3bb1544eb6ed528dca4ec7a20a4eed3c818f3da1.
AUTHORIZED_SCOPE: Work only on a NEW evidence-area copy of the legacy auth/queue test. Bind actual frozen candidate teddy_mp4_queue and owned synthetic DOWNLOAD_DIR; inspect other globals; retain real automatic-retry/selection/admission logic. Add independent execution/admission/state evidence and detection of internally caught errors, preserving existing race/duplicate and safety assertions. Negative detector checks may run inside the same test. Read the persistence suite namespace only; do not modify or execute it. Reuse Python 3.10.22 offline environment; execute only the 12-case suite once, stop on failure without fixes/reruns.
FROZEN: Preserve app.py bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3; teddy_mp4_queue.py cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649; teddy_download_safety.py 56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9; teddy_mp4_queue_smoke.py bca56172e1bd98bfd016cfef043967a4d143fd56691695d0a574fddd0e61a981; tests/startup_recovery_smoke.py 77ffda038b0346cd760032aa2ba78ccfd5a345c236a14244e3b7ae9a946b6470.
PROHIBITED: No product/frozen-test/persistence-test edit, prior evidence overwrite, canonical product/test publication, full regression rerun, operating data/service access as fixtures, real download/media/retry, Docker/install/network workaround or Writer/Stage11/dependency change. Writer participation is shared-task documentation only.
ACCEPTANCE: 12 cases pass with zero unexpected caught errors and independent real automatic-producer evidence; frozen SHA and original evidence unchanged. Even PASS leaves FULL_REGRESSION=INCOMPLETE, PERSISTENCE_11_CASES=NOT_RUN, BUILD/DEPLOY=NOT_RUN and DEPLOYMENT_GATE=BLOCKED. Record only actual outcome in both active documents and handoff, with readback.


## EXECUTION RESULT — auth/queue AST test repair and one 12-case retest PASS (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- The separate test-only approval was identically registered and remotely read back at b03a63187504bb119b7ed6e4974592fce96d3a6c. Previous failure evidence under evidence/full-regression-jt5u5cxi/ remains byte-identical; the old caught NameError has no stored traceback because the real monitor caught/logged it.
- AST_NAMESPACE_FIX=PASS: only the new evidence-area tests/offline_tests.py copy was changed. The real auto_retry_monitor is AST-extracted unchanged and receives the actual frozen candidate teddy_mp4_queue plus the fixture-owned temporary DOWNLOAD_DIR. Static symbol-table review found no remaining non-builtin global dependency missing from this namespace. Frozen mp4/safety/admin module paths and hashes were checked in the existing Python 3.10 environment before execution; app startup was never imported.
- HIDDEN_EXCEPTION_DETECTION=PASS; AUTO_RETRY_PRODUCER_EXECUTED=YES: observers verify actual monitor code as the caller of its two iteration-boundary checks and its checked persistence callback. The persistence observer delegates unchanged to the real transaction, then records selected task, previous state, memory, persisted bytes and queue. auto-first records exactly one automatic admission, retries 0->1, pending state and identical memory/disk record. bulk-first records one real monitor iteration with no duplicate admission and unchanged pending state/retries 0. Both threads' exceptions are collected. Original lock/blocking/manual duplicate assertions remain.
- Hidden caught exceptions are collected from active sys.exc_info at the test-local print boundary, not inferred solely from success log strings. Within the same test, deliberate missing-module NameError and wrong-module AttributeError are each rejected by the same acceptance assertions; disabled-monitor admission bypass is also rejected independently of error logs. All three negative cases preserve synthetic tasks, state-file bytes, empty queue and fragment SHA. The two injected caught errors are expected negative evidence, not unexpected errors.
- AUTH_QUEUE_12_CASES=PASS: exactly one invocation of /tmp/dl001-py310-testenv-20261019/bin/python tests/offline_tests.py with the existing OVERLAY_TEST_ROOT/RUNTIME/BASE_MODULES settings targeting the new evidence root and frozen runtime. Python 3.10.22; Flask 3.1.3; Werkzeug 3.1.9. Tests run=12, passed=12, failures=0, errors=0, exit=0; UNEXPECTED_CAUGHT_ERRORS=0; detector negative checks=3. No retries or other suite execution followed.
- Only test_actual_auto_manual_bulk_race and test result/audit reporting changed; all other 11 test method ASTs are identical, every old assertion is retained, the suite still has 12 test methods, Python 3.10 syntax and diff whitespace checks passed. Changed test SHA-256: fb3190a72691410fb44fd76a4fa18c7fb472fa093a5366415f23d85e85e81492.
- RUNTIME_SHA_UNCHANGED=YES; FROZEN_TEST_SHA_UNCHANGED=YES; OLD_EVIDENCE_UNCHANGED=YES. The three frozen runtime hashes and both focused/queue smoke hashes still match the approved values. Recorded preexisting candidate/evidence/persistence-source inventories are equal before/after. No owned synthetic test directories remain.
- PERSISTENCE_PRECHECK=ISSUES_FOUND: read-only AST review of the unrun test_auto_retry_uses_checked_transaction finds the same missing teddy_mp4_queue and DOWNLOAD_DIR globals. Its unchanged-state assertions also do not prove the injected persistence failure boundary was reached. The file SHA remains 7af6d001bf589efae30de096eb7f8fafd5774622f2c02fe9fa119c8e16ff4822. It was neither modified nor executed.
- New evidence: /tmp/dldws001-mp4-startup-safety-20261022/evidence/auth-queue-repair-yugxzyfw/ (tests/offline_tests.py, offline_tests.before.py, test-changes.diff, static-review.json, attempt.json, execution.json, auth-queue-12.log, evidence/auto-retry-audit.json, evidence/host-offline-results.json, protected-before/after.json, result.json). result.json SHA-256 107d9caeeb3c6db1f809ac4d29012341501b4ac05d44f8cfc020058fe3534968.
- PERSISTENCE_11_CASES=NOT_RUN; FULL_REGRESSION=INCOMPLETE; PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED. The previously passed HLS/yt-dlp 13 groups and focused 23 tests were not repeated. Remaining reservation/ENOSPC/ownership/concurrency checks were not executed. The legacy baseline-context child-lock/hash check and mocked individual MP4 retry dispatch still have their previously documented coverage limits.
- Only approval/result governance and handoff documents were published; no canonical product/test source was committed. No operating data/service/queue/media or Docker action, real download, Writer/Stage11/dependency change or package installation occurred. Docker access, fresh backup/live configuration and unresolved Writer socket safety remain blockers. Writer workstream participation is history tracking only.

NEXT_CHECKPOINT: separately scoped test-only repair of the persistence suite's missing globals and proof that injected storage faults are actually reached, then one 11-case execution. This 12-case PASS does not complete full regression or authorize deployment.


## DOCUMENT-FORMAT MAINTENANCE — DLDWS-001 (2026-10-23)

- User-approved records-only repair for repeated historical workstream fields; canonical HEAD at preflight `ac476f4a822317576d9963a638e78ee8abe14344`.
- Original document preserved byte-for-byte at `docs/governance/downloader/history/DLDWS-001_ACTIVE_WORK_before_field_normalization_ac476f4.md`, verified against original blob `5a4a886596fae7e56ed8a2940a24ce07e6892728`.
- Unchanged five-line current-state metadata: `downloader / IN_PROGRESS / DLDWS-001 / contract 1.0.0 / downloader,discovery-writer-safety`.
- Historical field lines quoted only; every original approval/result value and chronology remain present. Governance checker, router, contracts, Stage11 and operating product files untouched.
- Do not repeat raw column-zero metadata labels in later historical checkpoints; this is not new operational approval. Docker, backup, live configuration and Writer safety gates remain BLOCKED.


## SEPARATE USER-APPROVED CHECKPOINT — offline persistence 11-case harness repair (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- AUTHORIZATION: User explicitly approved continuing the next Downloader task after the GitHub workstream-record validation repair. That cross-workstream document normalization was verified on canonical commit `b94be7e042a09772fb21bf86858d381d71b673da`; its unchanged Project Governance CI PASS must remain preserved.
- OBJECTIVE: In the isolated MP4 Startup Safety candidate `/tmp/dldws001-mp4-startup-safety-20261022/`, repair only the copied persistence 11-case test harness's AST namespace dependencies (`teddy_mp4_queue`, fixture-owned `DOWNLOAD_DIR`, and other actual verified globals), and add fail-closed assertions proving the real injected persistence fault boundary is actually reached and errors cannot be swallowed as a false PASS. Execute the same 11-case offline suite once after correction, only if source/contract/preconditions match.
- PRIOR EVIDENCE: `/tmp/dldws001-mp4-startup-safety-20261022/evidence/auth-queue-repair-yugxzyfw/result.json`; auth/queue 12-case corrected test PASS; read-only persistence precheck ISSUES_FOUND. Prior persistence source SHA-256 recorded `7af6d001bf589efae30de096eb7f8fafd5774622f2c02fe9fa119c8e16ff4822`; verify exact original file and byte identity before changes.
- FROZEN PRODUCT SHA-256: `app.py=bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`; `teddy_mp4_queue.py=cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; `teddy_download_safety.py=56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9`.
- ALLOWED: Create a new isolated evidence directory and test-only copy; preserve every previous assertion/test identity; add independently observable injected-fault reached and caught-exception detection; verify safe offline Python 3.10 setup; run 11 tests once. Stop on first suite failure/error and report. Review only relevant source without editing product runtime. Document hashes, results, gaps and unchanged original evidence; readback the shared-task result documentation if produced.
- PROHIBITED: No product runtime/frozen test mutation, old evidence overwrite, changes to governance validation rules, real downloading/retry/remux, operational GANA/legacy job/task/queue/settings/media/NAS change, Docker build/deploy/restart/socket permission workaround, Writer socket/code, Stage11, Gluetun, Selkies, Jellyfin modification, hidden-error tolerance, weakened assertions, package/network workaround, canonical product/test publication or unapproved suites.
- ACCEPTANCE: Actual test method count and exit; zero unexpected swallowed errors; fault injection verifiably reached; input/result/state preserved as asserted; before/after SHA readback; `PRODUCTION_CHANGED=NO`, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`, `DEPLOYMENT_GATE=BLOCKED` regardless of technical result. Writer participation is shared-task coordination only. HLS/yt-dlp 13-group and auth/queue 12-case earlier PASS are not rerun or inflated into full-regression PASS.
- NEXT_DECISION: Evaluate persistence result, then separately authorize remaining lock/reservation/ENOSPC/ownership/concurrency verification. This approval authorizes no live operation.


## EXECUTION RESULT — isolated persistence harness repair and 11-case test PASS (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- The already registered checkpoint at approval commit 294604cd0dfa0fff5d3227a45e6ff69513cba5f2 was verified identically in both workstream records; no duplicate approval registration or live-state metadata was added. Approval Project Governance run 39871943314 completed successfully. Historical metadata normalization, original archives, CI policy, router and contracts remain unchanged.
- PERSISTENCE_AST_FIX=PASS: the new evidence-area copy of state_persistence_regression.py binds actual frozen teddy_mp4_queue and the fixture-owned DOWNLOAD_DIR in the actual auto_retry_monitor AST namespace. Symbol-table review finds no missing primary non-builtin globals. The existing corrected auth/queue fixture module is copied byte-identically for imports only; its 12-case suite is not run.
- FAULT_INJECTION_REACHED=YES; HIDDEN_EXCEPTION_DETECTION=PASS. Test observers delegate to the real checked persistence function without changing its save/rollback/queue decisions. Each injected exception object must appear in the actual propagated cause/context chain; ordinary unexplained exceptions are rejected rather than accepted merely because an expected fault also occurred. Known preexisting file collisions require matching FileExistsError paths. Observers inspect active exceptions at test-local logging, not success strings alone.
- Positive evidence includes 11 injected fault observations (open/partial-write/flush/file-fsync/replace/directory-fsync/queue-append, including two persistent-fsync errors) and two real no-clobber collision boundaries. The actual automatic producer calls checked persistence once, reaches its open ENOSPC, logs that same propagated transaction error, and retains original memory/state-file/queue/fragment invariants.
- Within the same automatic-retry test, deliberately missing-module NameError and disabled-monitor bypass both cause the same acceptance guard to reject absent transaction/fault execution. Both preserve synthetic task/state/queue/fragment bytes. The one deliberate NameError is expected negative evidence; UNEXPECTED_CAUGHT_ERRORS=0.
- PERSISTENCE_11_CASES=PASS: exactly one invocation of /tmp/dl001-py310-testenv-20261019/bin/python tests/state_persistence_regression.py, using existing OVERLAY_TEST_ROOT/RUNTIME/BASE_MODULES settings pointing to new evidence and frozen runtime. Python 3.10.22, Flask 3.1.3, Werkzeug 3.1.9. Tests run=11, passed=11, failures=0, errors=0, exit=0; unittest elapsed 1.772s. No follow-up suite or rerun was executed.
- Original source SHA-256 7af6d001bf589efae30de096eb7f8fafd5774622f2c02fe9fa119c8e16ff4822 was verified at /tmp/dldws001-mp4-startup-safety-20261022/evidence/full-regression-jt5u5cxi/legacy-harness/tests/state_persistence_regression.py. All old assertions and all 11 test IDs remain; syntax/diff checks passed. Only the new test copy changes: SHA-256 b35cfb9e77471709fafb7567d41b3931df4bbec6db20f67dcda9580daaac5377. Its copied offline_tests.py fixture stays fb3190a72691410fb44fd76a4fa18c7fb472fa093a5366415f23d85e85e81492.
- RUNTIME_SHA_UNCHANGED=YES; ORIGINAL_TEST_EVIDENCE_PRESERVED=YES. Frozen app.py bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3, teddy_mp4_queue.py cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649 and teddy_download_safety.py 56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9 remain identical. Recorded prior candidate, focused tests, original persistence source and historical evidence inventories match before/after; no owned synthetic test directories remain.
- Evidence: /tmp/dldws001-mp4-startup-safety-20261022/evidence/persistence-repair-3_smdk0f/ (tests/state_persistence_regression.py, unchanged fixture import, state_persistence_regression.before.py, static-review.json, changes.diff, attempt.json, execution.json, persistence-11.log, evidence/fault-audit.json, evidence/state-persistence-regression.json, protected-before/after.json, result.json). result.json SHA-256 db0926d46237764084f5905f23d3b9e369298835a710831e251ce844c4bc1677.
- FULL_REGRESSION=INCOMPLETE; PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED. Prior HLS/yt-dlp 13-group, focused 23-case and auth/queue 12-case results were reused, not repeated. Remaining lock/reservation/ENOSPC/ownership/concurrency verification was not performed. Persistent directory-fsync failure still leaves crash durability UNKNOWN, although tested admission is refused and prior in-process bytes/memory are restored.
- Product/runtime/test code was not published to canonical. Only result documentation is appended with historical task metadata quoted. No operating Docker/task/queue/settings/media/NAS or service action, real download/FFmpeg/publication, Writer/Stage11/Gluetun/Selkies/Jellyfin change or dependency installation occurred. Writer participation is coordination only. Docker access, fresh trusted backup, live configuration and unresolved Writer socket safety remain independent blockers.

NEXT_CHECKPOINT: remaining isolated lock/reservation/ENOSPC/ownership/concurrency regression verification; requires its separately scoped execution checkpoint. This technical 11-case PASS neither completes full regression nor authorizes deployment.


## SEPARATE USER-APPROVED CHECKPOINT — isolated MP4 lock/reservation/ENOSPC/ownership/concurrency regression (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- AUTHORIZATION: Explicit user approval in the current chat, after the isolated persistence 11-case PASS recorded at canonical `ae0165d43a42a42ab43933af70dafab6b1b7c0bf`. This permits the remaining scoped offline safety regression only, **not** product edits, operational recovery or deployment.
- OBJECTIVE: Validate the already-frozen MP4 startup safety runtime under isolated/synthetic lock exclusivity (including cross-process contenders), reservation accounting / ENOSPC at admission and runtime, ownership and no-clobber collisions, and automatic/manual/bulk concurrency and duplicate-admission prevention. Preserve explicit ERROR/failed queue hold, safe normal-interruption resume, PAUSED/CANCELLED/ambiguous holds, and publication constraints. Distinguish actual executed paths from mocked routing or old baseline-context checks. Report any uncovered branch as COVERAGE_GAP, not PASS.
- TARGET: Existing isolated candidate `/tmp/dldws001-mp4-startup-safety-20261022/`; frozen app.py SHA-256 `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`; teddy_mp4_queue.py `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; teddy_download_safety.py `56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9`. Verify test files and existing evidence inventories/readbacks against their recorded hashes.
- REUSED EVIDENCE: HLS/yt-dlp 13-group PASS, startup focused 23-method PASS, auth/queue 12-case PASS, persistence 11-case PASS; no reruns or implied broader proof. Separate last persistence result under `evidence/persistence-repair-3_smdk0f/`. Persistent directory-fsync crash-durability remains UNKNOWN without a dedicated authorized crash test.
- ALLOWED: Read-only preflight to map applicable previously approved offline tests and actual current-runtime execution pathways. Run safe existing targeted offline tests using existing dependency isolation, plus the smallest test-only fixtures/assertions needed to close concrete uncovered properties, in fresh isolated evidence directories. Use temp-owned files, synthetic queues, bounded child processes, strict cleanup of owned temp assets and before/after source/data hashes. Verify no unexpected caught errors; stop after first failure or unsafe/unknown precondition. Do not change any product runtime or protected candidates. Report actual test counts and every unknown.
- SAFETY MATRIX: (1) globally one MP4 executor despite multiple contenders and processes, lock release only by owner; (2) reservation prevents oversubscription and releases correctly on abort/ENOSPC, preserved partials; (3) file/path ownership, no-clobber/collision and publication race protections; (4) simultaneous auto/manual/bulk producers never bypass failure hold, duplicate admission or transactional persistence; (5) pause/cancel/ambiguous/error protections throughout selection, execution and publication. Test with isolated injectors/stubs only where external side effects would otherwise occur, never stub internal safety checks. Verify state/queue/media byte invariants.
- PROHIBITED: No Docker/Compose/socket privilege work, build/deploy/restart or operating-service action; no real download/remux/FFmpeg/NAS publication, GANA or four legacy jobs/production tasks/queue/settings/media or protected dirty-worktree mutation; no Writer socket/code/test operation, Stage11, Gluetun, Selkies or Jellyfin changes; no canonical product/test source publication, frozen runtime edits, package install/network workaround, disabling safety guards, broad host scans, or alteration/deletion of old evidence.
- ACCEPTANCE: Separate LOCK, RESERVATION_ENOSPC, OWNERSHIP_NO_CLOBBER, CONCURRENCY, FAILED_JOB_HOLD and COVERAGE_GAPS outcomes, with positive+negative evidence tied to actual runtime (not formal green-only). Record suite/test counts, tool/runtime hashes before/after, any tests added, test-only changes, exact evidence path and bytes-invariant observations; abstain from FULL_REGRESSION=PASS if any requested case remains untested. Product code and operations unchanged. BUILD=NOT_RUN, DEPLOY=NOT_RUN, DEPLOYMENT_GATE=BLOCKED regardless of technical result. Writer workstream entry is cross-workstream traceability only; unresolved Docker, backup/source-manifest/live-config, Writer safety and durability gates persist.
- NEXT_DECISION: Review isolated regression findings and coverage gaps; do not infer production readiness or authorize deployment from this checkpoint.


## EXECUTION RESULT — residual MP4 safety regression stopped on inherited-lock ownership FAIL (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- The already registered shared checkpoint at 877205ce60d02092c6ba99ae5e41e2bc0613f76b matched both workstreams and its Project Governance run 39873219653 completed successfully. No duplicate approval or live-state metadata was added. Frozen runtime/test provenance and the four previous scoped PASS records were verified before execution; their suites were not rerun.
- First map the gaps: previous current queue-flock, remux-child, failure-hold, auth/queue and persistence evidence did not establish release authority on fork-inherited MP4 lock objects, complete reservation accounting/ENOSPC, concurrent output ownership or real individual-MP4 retry dispatch concurrency. An explicit coverage-plan.json preserves the reused versus pending boundaries.
- Executed once, fail-fast, Python 3.10.22: four targeted lock checks; 3 PASS / 1 FAIL / 0 ERROR. Existing unmodified _test_download_width_with_serial_remux passed (2/4 threaded contenders, actual RemuxTransaction maximum=1). Existing _test_process_lock_and_task_claim passed (cross-process storage/MP4 exclusivity and duplicate task claims). Existing _test_cancel_and_lock_failure passed (cancellation while waiting and permission failure). These were selected from the existing safety smoke, not a rerun of any previously passed complete suite.
- New test_04_non_acquirer_release_cannot_open_parent_critical_section FAIL: parent PID 4 acquired the actual MP4 lock; a separate unsuccessful lock object's release left it protected. A fork child PID 15 then used the inherited actual lock object/FD without calling acquire, and release returned normally. The parent still had acquired=True and its FD open and had not ended its critical section, yet an independent new contender acquired the same lock. Actual observation and AssertionError traceback are preserved.
- Scope of this finding: the shared open-file-description / inherited lock-object boundary. It does not establish an operating incident or that an unrelated process can release an inaccessible descriptor. InterProcessFileLock.release currently performs flock(LOCK_UN) using self.acquired/self.fd without checking the acquiring process identity. The expected non-acquirer-release safety property is therefore FAIL in this concrete scenario. No product implementation was changed or proposed as already fixed.
- Per stop-on-failure policy, no remaining reservation, runtime ENOSPC, concurrent-output ownership/no-clobber or actual MP4 auto/manual/bulk extension ran. No test/runtime fix or retry followed. Normal failure/paused/cancelled/ambiguous holds and validated normal interruption are reused only from the prior focused 23-case evidence.
- LOCK_EXCLUSIVITY=FAIL; RESERVATION_ENOSPC=INCOMPLETE; OWNERSHIP_NO_CLOBBER=INCOMPLETE; AUTO_MANUAL_BULK_CONCURRENCY=INCOMPLETE; FAILED_JOB_HOLD=PASS (reused prior scoped evidence); FULL_REGRESSION=FAIL. TESTS_RUN=4, PASSES=3, FAILURES=1, ERRORS=0; UNEXPECTED_CAUGHT_ERRORS=0.
- SAFETY_COVERAGE_GAPS: non-acquirer release ownership failed; remaining reservation/ENOSPC, ownership/queue-identity/collision and real individual-MP4 retry concurrency were not run after failure. Persistent directory-fsync crash durability remains UNKNOWN. Earlier mocked individual retry dispatch and old BASE_CONTEXT lock/hash checks are not substituted for current-runtime proof.
- Evidence: /tmp/dldws001-mp4-startup-safety-20261022/evidence/remaining-safety-sq81cb50/. Includes coverage-plan.json, static-review.json, attempt.json, execution.json, lock-boundary.log, evidence/lock-suite-result.json, evidence/lock-owner-observation.json, STOP.json, protected-before/after.json and result.json. result.json SHA-256 ac2ab8d1687579cb427739b7040352008cfdd29ca4665106edcfda94b06161e5.
- New test file tests/lock_boundary_checks.py SHA-256 58e2259ec6da541778546b014b9055fcbaa2a4d14f5212ca14fbaa10b219a6ce. Copied existing safety smoke tests/existing_download_safety_smoke.py SHA-256 6b3140673fb579e023fbb3069909bff99357521226a7e84512050f7dd966e5e8 is byte-identical to its original; existing assertions remain intact. Locks and RemuxTransaction were real; no lock or internal safety decision was mocked.
- RUNTIME_SHA_UNCHANGED=YES; ORIGINAL_EVIDENCE_PRESERVED=YES. app.py bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3; teddy_mp4_queue.py cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649; teddy_download_safety.py 56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9 and all recorded preexisting evidence/test bytes are unchanged. Owned temporary test roots are empty after cleanup; bounded child processes exited, no media worker or external service ran.
- PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED. Only result documentation is published with historical state fields quoted. No canonical product/test publication, operating Docker/service/task/queue/settings/media/NAS/Stage11/Writer/Gluetun/Selkies/Jellyfin action or dependency installation occurred. Writer participation remains shared-task coordination only. Docker access, latest backup/source manifest, live configuration, Writer socket safety and storage durability blockers remain independent and unresolved.

NEXT_CHECKPOINT: review supported ownership/lifetime of inherited MP4 lock descriptors and separately authorize any minimal runtime correction plus retained negative test. Preserve this failure and stop; do not automatically resume remaining tests, deployment, GANA recovery or legacy job processing.


## SEPARATE USER-APPROVED CHECKPOINT — fork-inherited MP4 lock ownership minimum correction (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- AUTHORIZATION: Explicit user approval in current conversation after inherited lock regression FAIL. Scope: review actual lock owner/lifetime at fork boundary; produce minimal **isolated candidate-only** runtime correction in `/tmp/dldws001-mp4-startup-safety-20261022/` and retain/extend the failing negative test; run a narrowly focused offline lock regression. No code publication, Docker build or production action.
- BASELINE: canonical `7d1f0766a5b971511eb4f69afce0d79823f6a6aa`; frozen candidate source prior to change: `app.py` SHA-256 `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`, `teddy_mp4_queue.py` SHA-256 `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`, `teddy_download_safety.py` SHA-256 `56c9a868736443fd05ec51b776dd948727d54495296dc254c8dc54fd1fad1ee9`. Original failure evidence `evidence/remaining-safety-sq81cb50/`; `tests/lock_boundary_checks.py` SHA-256 `58e2259ec6da541778546b014b9055fcbaa2a4d14f5212ca14fbaa10b219a6ce`.
- OBSERVED DEFECT: A child forked from a parent holding actual `InterProcessFileLock` inherits lock object/FD/open-file-description, invokes inherited `release()` without acquiring it itself, and prematurely unlocks the parent's MP4 critical section. The parent remained active while another contender acquired. This is a reproduced inherited-descriptor boundary failure; no operating incident was established.
- MANDATORY PREFLIGHT: confirm actual CT worktree/root/branch/origin/dirty state, all seven shared/workstream governance documents, chosen task and evidence/hash provenance. Inspect actual `InterProcessFileLock`, its users, release/close paths, fork, owner PID handling, context cleanup, reentrant/reacquisition behavior. If a correction changes approved ownership policy or extends into Writer/Stage11/shared resources, stop and request clarification; do not improvise broader design.
- ALLOWED: minimal change in isolated `teddy_download_safety.py` if source review confirms this is the owning implementation, with any needed test-only fixtures in a new evidence location. Enforce that child/nonacquiring process cannot issue `flock(LOCK_UN)` through inherited parent-held state. A child may safely close only its inherited local FD without releasing the parent's lock; verify actual semantics rather than assuming. Preserve same-process acquire/release and context manager/error cleanup; reject inherited acquired state or handle it fail-closed. Retain original failing test as real negative coverage, plus same-process, fresh child-acquire, nonowner/failed-acquire and context-cleanup coverage where safely applicable.
- EXECUTION: record before hashes and original failure; create new uniquely named test evidence; run exactly one focused set of the original four lock tests plus strictly scoped ownership regression after patch; fail-fast on a failure, hidden error or incomplete test path. Do not run the remaining reservation/ENOSPC/ownership/publication/auto-manual-bulk suites, old 13/23/12/11 suites, or real media. Retain before/after source/fixtures SHA-256 and exact test execution counts.
- PROHIBITED: no change to `app.py` or `teddy_mp4_queue.py`, protected preexisting candidate/evidence/worktrees or canonical code; no Docker/Compose build/restart/deploy/socket change, permission bypass, network/package install, GANA/legacy reprocessing, operating tasks/queue/settings/MP4/TS/parts/NAS/Jellyfin; no Writer socket/module/tests, Stage11 or other service modification; no weakening any test or changing governance contracts/router/CI. Writer participation is shared-task coordination only.
- ACCEPTANCE: inherited child `release()` must not open parent's critical section; true owner normal release and subsequent independent contender work; cross-process exclusion; thread serialization, cancel/error cleanup, ownership identity and no unexpected swallowed exception evidence. Report actual PASS/FAIL/INCOMPLETE, changed candidate SHA, retained failure evidence, test counts/hashes and all unresolved gaps. `PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED` irrespective of focused outcome.
- NEXT_DECISION: review corrected lock-focused evidence; remaining reservation/ENOSPC/no-clobber/real retry-concurrency tests require separate checkpoint. Docker access, backup/source manifest/live configuration, Writer safety and crash durability remain independent unresolved blockers.


## DLDWS-001 isolated lock ownership correction — result (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- `LOCK_ROOT_CAUSE=CONFIRMED`; `LOCK_OWNER_FIX=PASS`; `INHERITED_RELEASE_GUARD=PASS`; `PARENT_LOCK_PRESERVED=YES`; `NORMAL_ACQUIRE_RELEASE=PASS`; focused lock regression `PASS`.
- One Python 3.10.22 run: 6 tests, 6 PASS, 0 FAIL, 0 ERROR; unexpected caught errors 0. Fork child release closed only its inherited descriptor; the parent remained locked until its own release. A child independently acquired/released after the owner released. Context exception cleanup and the force-killed-parent subprocess FD guard passed.
- Isolated candidate only: `teddy_download_safety.py` SHA-256 `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. `app.py` and `teddy_mp4_queue.py` hashes unchanged. New focused test SHA-256 `1f4e6d7dd235e19da2fe7222c1bc052a95d1d197eceaa10142144b6fefbd2fe3`.
- Evidence: `/tmp/dldws001-mp4-startup-safety-20261022/evidence/lock-owner-fix-vhzoco2j/`; result JSON SHA-256 `55a739f9a85c6140c710335caaf8a2c275f0c0897738f77b1bd174ce54015ed9`. The original failure evidence and all 95 preexisting candidate files outside the allowed runtime were verified unchanged.
- `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `DEPLOYMENT_GATE=BLOCKED`. Reservation/ENOSPC, ownership/no-clobber/publication, real retry concurrency and persistent directory-fsync crash durability remain unresolved. No product/test code publication.
- Next checkpoint: separately approved remaining isolated safety regressions; retain the original failure evidence.


## SEPARATE USER-APPROVED CHECKPOINT — remaining isolated MP4 reservation, ownership and retry-race verification (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- AUTHORIZATION: Explicit user approval after the fork-inherited lock-owner fix 6/6 focused PASS. This checkpoint authorizes only offline synthetic **verification** of the three remaining Downloader safety areas; no product-runtime modifications, real operation, build or deployment. Writer workstream joins as DLDWS-001 record coordination only; Writer socket/code/tests are untouched.
- CANONICAL_BASE: `939f27595c2d48487be9fa7afddb88f752a55c3b`, branch `teddy-subtitle-stage11`; preserve original user-approved contract/router and historical metadata normalization (only one unquoted current-state header in each ACTIVE_WORK).
- TARGET: isolated candidate `/tmp/dldws001-mp4-startup-safety-20261022/`. Preflight SHA-256: `app.py=bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`, `teddy_mp4_queue.py=cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`, `teddy_download_safety.py=8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d` (post lock-fix). Verify prior original failure and lock-fix evidence SHA inventories, test-file lineage and protected working trees before executing.
- PREVIOUS_EVIDENCE: last targeted inherited-lock six-test PASS `evidence/lock-owner-fix-vhzoco2j/result.json` SHA-256 `55a739f9a85c6140c710335caaf8a2c275f0c0897738f77b1bd174ce54015ed9`; original observed lock FAIL `evidence/remaining-safety-sq81cb50/` retained. Prior HLS/yt-dlp 13 groups, startup 23, auth/queue 12, persistence 11 are scoped PASS only, NOT_RERUN. Directory-fsync failure crash-durability still UNKNOWN.
- SCOPE A — RESERVATION/ENOSPC: test actual reservation implementation with independent simultaneous claimants, prevention of oversubscription, bounded reservation release/failure behavior and runtime/admission ENOSPC protection; preserve fragment/partial/output and task-state invariants. Do not fill host disks or alter live tasks/media.
- SCOPE B — OWNERSHIP/NO-CLOBBER/PUBLICATION: test actual result/queue/task ownership identity, conflicting output claimants and existing final file no-overwrite protection; verify checked publication blocks wrong owner, prior-failure, ambiguous, cancellation and target-replacement races at the actual applicable guard. Use synthetic fixture-owned paths and bytes.
- SCOPE C — AUTO/MANUAL/BULK RETRY CONCURRENCY: separately observe real current-runtime admission decisions for each producer and overlaps, not merely mocked dispatch or old BASE_CONTEXT lock/hash checks; prevent duplicate admission, failure-hold bypass, incorrect queue or persistence transitions. Detect unexpected internally caught exceptions and enforce actual path-execution assertions; leave unavailable branches COVERAGE_GAP.
- EXECUTION RULE: map existing relevant tests and reused evidence with read-only review; then run only safe scoped previously-approved offline tests (or minimal new TEST-ONLY isolated fixture/assertions for a clearly demonstrated gap), in staged groups A then B then C, each selected group at most once with fail-fast stop between groups. No broad/all suites or silent retries. Use isolated Python 3.10 environment only if dependency and actual source provenance match; no installation or network bypass. A false green from stubs, skipped guard or caught error is FAIL. No changes to any product runtime, approved original test suite, prior evidence, real service or protected worktree. Fresh unique evidence, before/after SHA-256 inventories, bounded processes, and only fixture-owned cleanup.
- ACCEPTANCE: report `RESERVATION_ENOSPC`, `OWNERSHIP_NO_CLOBBER`, `AUTO_MANUAL_BULK_CONCURRENCY` each PASS/FAIL/INCOMPLETE, and `FAILURE_HOLD`, `LOCK_OWNER_FIX` as reused scoped evidence; actual test counts per group, assertions/path observations, unexpected caught errors, remaining gaps, evidence/result hashes. Any unexpected error/failure/unreachable path blocks next group. `FULL_REGRESSION=PASS` only if all specifically claimed branches were actually verified and no requested coverage gap remains, never conflating prior test PASS with production safety. `PRODUCTION_CHANGED=NO`, `BUILD=NOT_RUN`, `DEPLOY=NOT_RUN`, `DEPLOYMENT_GATE=BLOCKED` regardless.
- PROHIBITED: no Docker build/permission/restart/deploy, real download/remux/FFmpeg, NAS/Jellyfin publication, GANA-3223 or protected legacy-job processing, live task/queue/settings/media/TS/MP4/partial manipulation; no Writer socket/service/test change, Stage11, Gluetun or Selkies change, contract/router/CI change, product-code commit, weakened assertions, cleanup of old evidence/dirty worktrees, forced Git update or automated progression beyond these three test groups.
- NEXT_DECISION: on results, review remaining safety/durability or production-readiness gates separately. No operating action implied by test PASS.

## 2026-10-23 — Remaining MP4 safety regression results

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- This records the separately authorized isolated offline regression checkpoint. It adds no approval, changes no runtime or test code, and makes no production-readiness claim.
- `RESERVATION_ENOSPC=PASS`: group A ran once under Python 3.10.22, 4/4 checks passed. The checks exercised actual candidate reservation/admission and `RemuxTransaction` behavior with synthetic capacity and an injected ENOSPC at the FFmpeg boundary. Reservation release was observed; task memory and test-owned durable state stayed consistent; queue record, fragment, filelist and resume manifest were unchanged.
- `OWNERSHIP_NO_CLOBBER=PASS`: group B ran once, 9/9 checks passed against actual candidate ownership and publication guards. Conflicting claims, existing outputs, wrong task/manifest identity, failed/cancelled/paused/ambiguous states and a final-path race were rejected without changing existing bytes.
- `AUTO_MANUAL_BULK_CONCURRENCY=INCOMPLETE`: group C ran once. Automatic+manual, manual+bulk, and automatic+manual+bulk each admitted the shared job exactly once through observed candidate persistence/queue paths. The fourth failed-job-hold refresh check stopped in its test harness before reaching runtime: `NameError: hashlib is not defined` at `group_c_retry_concurrency.py:190`. Per the fail-fast rule, no test fix or rerun followed.
- `FAILED_JOB_HOLD=PASS` is reused from the prior scoped focused fixture suite (23/23), result `/tmp/dldws001-mp4-startup-safety-20261022/evidence/focused-fixture-retest-91ov7fji/result.json`; it was not rerun here. The current C hold-refresh branch itself remains unverified.
- `LOCK_OWNER_FIX=PASS` is reused from the prior focused lock-owner suite (6/6), result SHA-256 `55a739f9a85c6140c710335caaf8a2c275f0c0897738f77b1bd174ce54015ed9`; it was not rerun here.
- Counts: A 4 run / 4 pass / 0 fail / 0 error; B 9 / 9 / 0 / 0; C 4 checks / 3 pass / 0 assertion failure / 1 harness error. Aggregate: `TESTS_RUN=17`, `PASSES=16`, `FAILURES=0`, `ERRORS=1`. Unexpected caught errors in the three exercised automatic-monitor race paths: 0. The one error was the test harness NameError.
- `FULL_REGRESSION=INCOMPLETE`; `SAFETY_COVERAGE_GAPS`: failed-job-hold current-runtime refresh path was not reached because of the harness error; persistent directory-fsync crash durability remains UNKNOWN. No claim is made beyond the tested branches and reused evidence.
- Frozen candidate runtime SHA-256 before/after was unchanged: `app.py` `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`; `teddy_mp4_queue.py` `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; `teddy_download_safety.py` `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`.
- `ORIGINAL_EVIDENCE_PRESERVED=YES`; historical failure evidence and prior passing evidence remain unchanged. New evidence directory: `/tmp/dldws001-mp4-remaining-safety-20261023-ptuVzE/`. Aggregate `result.json` SHA-256: `ac606c4e12213a62c355997f2b86fd0088b78c72efa0231a2f2cd3fe858b1ae5`; `coverage.json` SHA-256: `067fe9312ff886df777ed14752552f628058f5d29c90e92887728202fd832c59`.
- Group evidence: A result `3cdab726c328e72b8d8dd29ed9e4e290c6814007eae2ee5ce531211fb7b2a6df`, runner `dfedff5f9ef711610878ed4ddf22d64b6f5f74c798ff9fc3a9599643b0292cfc`; B result `6fde2c6f88d123e25b4398f4098d6bb4a75d72512358a52d1c5b0c69b8566004`, runner `aff86a967756f4426eff0eb28eb48b18c1b09ee7bff160823675933e014d497f`; C result `3cc358e3db9ba17e5788eb36ee2ffc0435e0c1b4660e70c1e6e996a71c09843f`, runner `3a027e941d6062c1836feb3dcf4948d582884f80f3a3f2fb865fb4450a9b9789`.
- `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `DEPLOYMENT_GATE=BLOCKED`. No real download, operating FFmpeg, Docker/service/task/queue/settings/media, Writer, Stage11, Gluetun, Selkies, NAS or Jellyfin action occurred. Writer remains coordination-only. Docker access, current backup/source-manifest verification, live configuration, Writer socket safety and storage durability remain independent unresolved gates.

NEXT_CHECKPOINT: fix only the isolated test harness's missing `hashlib` import under a separately approved test-only checkpoint, then run only the failed hold-refresh test once if authorized. Preserve all current and historical evidence; do not infer deployment or recovery permission.


## SEPARATE USER-APPROVED CHECKPOINT — one C hold-refresh test-only hashlib repair (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- AUTHORIZATION: User explicitly approved only repairing the missing `hashlib` import in the **isolated Group C test harness** and rerunning only the previously interrupted failed-job-hold refresh test once. This is not approval for product-code changes, whole-suite reruns, operational changes, Docker build or deployment. This checkpoint is separately authorized after the prior 16 PASS / 1 harness ERROR report.
- CANONICAL_BASE: `0309a1251ea6ee9237612659250772fec2f816ad`, branch `teddy-subtitle-stage11`, both workstreams DLDWS-001 IN_PROGRESS, contract 1.0.0; retain the normalized historical metadata scheme, governance validator and previous evidence unchanged.
- TARGET: Existing isolated runtime candidate `/tmp/dldws001-mp4-startup-safety-20261022/` and previous Group C evidence `/tmp/dldws001-mp4-remaining-safety-20261023-ptuVzE/`. The prior runtime candidate is frozen: `app.py=bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`; `teddy_mp4_queue.py=cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; `teddy_download_safety.py=8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. Original aggregate result SHA-256 `ac606c4e12213a62c355997f2b86fd0088b78c72efa0231a2f2cd3fe858b1ae5`; original Group C runner SHA-256 `3a027e941d6062c1836feb3dcf4948d582884f80f3a3f2fb865fb4450a9b9789`.
- FAILURE TO CORRECT: The fourth Group C failed-job-hold refresh test failed before entering the candidate runtime with harness `NameError: hashlib is not defined` near `group_c_retry_concurrency.py:190`. Earlier A 4/4 and B 9/9 PASS, and C's first three race checks PASS, are retained as prior evidence, not rerun. Prior focused failed-job hold 23-case PASS remains separately scoped; it does not prove this exact current-runtime C refresh route.
- PREFLIGHT: Check real worktree/branch/origin/dirty state, all applicable root/common/workstream AGENTS/contract/ACTIVE_WORK files, exact authorized checkpoint and original evidence/test byte hashes. Read the test's import/reference and chosen test-selector path; verify the error is strictly in the harness. Stop if the actual runtime is the source of the error, if input identity differs, if the test cannot be safely isolated, or if a broader correction is needed.
- ALLOWED: Create a NEW uniquely named fixture/evidence location; copy the original Group C test runner byte-for-byte, then add only the required `hashlib` import or minimal necessary namespace binding. Do not rewrite or weaken the preexisting assertion or other test paths. Check syntactic/AST integrity and explicit selection of ONLY hold-refresh. Execute the single selected failed-job-hold refresh case once in isolated Python 3.10 environment with actual candidate admission, queue, persistence, hold policy and fault detection active. The monitor's unexpected caught exceptions, test-only unrelated producer effects, and unreachable paths must fail the assertion; independently establish actual candidate path reached, failed-job remains held, queue/state/output/fragment bytes unchanged. On failure, error or mismatch, stop without retry. Do not run the other three Group C cases or any other suite.
- PROHIBITED: No changes to frozen product runtime, canonical product/test source, original test/evidence directories, old passing artifacts, protected dirty worktrees, Git contracts/router/CI; no Docker/socket privilege/build/restart/deploy, actual download, GANA-3223 or four historical jobs, FFmpeg/NAS/Jellyfin publishing, operating tasks/queue/settings/media/.parts/TS/MP4, Writer socket/code/tests, Stage11, Gluetun, Selkies, package/network workarounds. Writer workstream participates in shared DLDWS-001 documentation only.
- ACCEPTANCE: `HASHLIB_TEST_FIX`, `HOLD_REFRESH_PATH_REACHED`, `CURRENT_RUNTIME_FAILED_JOB_HOLD`, `UNEXPECTED_CAUGHT_ERRORS`, exact single-case run/pass/error count, before/after three candidate hashes and fixture hashes, original evidence preservation, new result JSON/hash, precise remaining durability gap. Preserve `FULL_REGRESSION=INCOMPLETE` if crash-durability/other coverage is unresolved; `PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED` regardless of result.
- NEXT_DECISION: Evaluate this isolated hold-refresh result before separately considering directory-fsync crash durability and remaining operational readiness gates. No automatic follow-on execution or production authorization.

## 2026-10-23 — Group C failed-job-hold refresh single-test result

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- The separately registered checkpoint was verified in both ACTIVE_WORK files at the approval base. Only the isolated Group C test harness copy was changed; no product source was changed.
- `HASHLIB_TEST_FIX=PASS`: source runner SHA-256 `3a027e941d6062c1836feb3dcf4948d582884f80f3a3f2fb865fb4450a9b9789` matched the pinned original. The isolated copy added only `import hashlib`; its SHA-256 is `ca64b4b90d4d9c96ea4aa6c2edcc60d2cca9497e4edef4c8f6806a8b6b36f92a`. Removing the import line recreates the original source. The selected method was syntax-checked before execution.
- Exactly one test ran with Python 3.10.22: `python -m unittest -v group_c_retry_concurrency.RetryConcurrencyGroup.test_04_explicit_failed_mp4_job_is_held_by_startup_admission`. Result: `TESTS_RUN=1`, PASS=0, FAIL=1, ERROR=0; process exit 1. No retry or further test ran.
- `HOLD_REFRESH_PATH_REACHED=YES` for the direct candidate checks: `owns_task_record()` returned true and actual `_eligible_job()` returned no eligible MP4 job; the actual extracted `auto_retry_monitor` was also invoked with the explicit failed MP4 record. Its no-unexpected-caught-error assertion passed. `CURRENT_RUNTIME_FAILED_JOB_HOLD=INCOMPLETE` because the overall test failed before all post-monitor preservation assertions completed.
- `GROUP_C_HOLD_REFRESH=FAIL` as a test result. The failure was an assertion at runner line 216: the test expected the entire synthetic `.tasks.json` byte hash to remain unchanged, but it changed from `dff963982adda95d0fbf86f5767a819e0c60d731032151f3c40a2bae7b30063d` to `0f3fe9b869d7ce0b32fa4e299527aca7cbaa6e8da8952f497a232c4472cbbf35`.
- Static fixture/runtime review identifies the test setup issue: `make_fixture()` inserts an eligible `synthetic-network-error` task before the test adds its explicit failed MP4 task. The real monitor is configured with auto-retry enabled and legitimately persists/enqueues eligible network-error jobs; the state hash assertion therefore observes an unrelated synthetic task transition. The in-memory MP4 failure-record equality assertion immediately before the hash check passed. Assertions after the failing hash comparison—including the queue-file hash and empty-queue checks—did not execute, so those outcomes are not claimed. This failure does not establish a product defect or a complete pass for the MP4 hold path.
- `UNEXPECTED_CAUGHT_ERRORS=0` in the reached monitor invocation. The one test failure was the fixture-wide state-hash assertion, not a hidden exception.
- Runtime SHA-256 remained unchanged: `app.py` `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`; `teddy_mp4_queue.py` `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; `teddy_download_safety.py` `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. `ORIGINAL_EVIDENCE_PRESERVED=YES`: prior aggregate result SHA-256 remains `ac606c4e12213a62c355997f2b86fd0088b78c72efa0231a2f2cd3fe858b1ae5`; prior Group C result SHA-256 remains `3cc358e3db9ba17e5788eb36ee2ffc0435e0c1b4660e70c1e6e996a71c09843f`.
- New evidence: `/tmp/dldws001-mp4-hold-refresh-20261023-n7b221km/`; `result.json` SHA-256 `5f6857cbec5085ff039eebeb8553d958266c2580f9c6b79a431019d8b990c54f`; execution log SHA-256 `c5dcbe457599bcbcf234c6cb43295dd8b545a9dbf47f634e0a05958d019b9e1a`.
- `FULL_REGRESSION=INCOMPLETE`; persistent directory-fsync crash durability remains UNKNOWN. `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `DEPLOYMENT_GATE=BLOCKED`. No live data, service, Docker, media, Writer, Stage11 or other production resource was changed; no test/product code was published.

NEXT_CHECKPOINT: decide whether to separately authorize a test-only fixture-isolation correction and a single rerun of this hold-refresh case. Do not repeat other Group C tests or proceed to production work.


## SEPARATE USER-APPROVED CHECKPOINT — isolated Group C MP4 hold-refresh fixture correction and single retest (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- APPROVAL: User explicitly approved a test-only isolation change for the single previously failing Group C failed MP4 job hold-refresh test and precisely one rerun of that selected test. No product runtime or production/build/deploy work is approved.
- BASE: canonical `d019f9669e12b695295fc661055cfc7acbdf4519`, branch `teddy-subtitle-stage11`. Both shared DLDWS-001 workstreams are IN_PROGRESS, contract 1.0.0. This entry adds no new task ID, does not alter contracts/router/CI, and preserves history in quoted fields.
- PREVIOUS FAILURE: Group C selected method `group_c_retry_concurrency.RetryConcurrencyGroup.test_04_explicit_failed_mp4_job_is_held_by_startup_admission` reached real monitor but failed after a synthetic fixture-inserted, *eligible* `synthetic-network-error` task was legitimately retried and mutated the entire temporary `.tasks.json`; pre-existing assertion required byte identity. The failed MP4 memory hold equality had passed, but subsequent queue/state/file assertions were not executed. No product defect is concluded and no prior failure evidence is erased.
- PINNED SOURCE/EVIDENCE: isolated runtime `/tmp/dldws001-mp4-startup-safety-20261022/`; `app.py` SHA-256 `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`; `teddy_mp4_queue.py` SHA-256 `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; `teddy_download_safety.py` SHA-256 `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. Prior evidence `/tmp/dldws001-mp4-hold-refresh-20261023-n7b221km/result.json` SHA-256 `5f6857cbec5085ff039eebeb8553d958266c2580f9c6b79a431019d8b990c54f`. Prior test copy with hashlib import SHA-256 `ca64b4b90d4d9c96ea4aa6c2edcc60d2cca9497e4edef4c8f6806a8b6b36f92a`.
- PREFLIGHT: Verify actual worktree/root/branch/origin/dirty state, all required governance docs, approval/readback, SHA invariants, test selector, fixture contents, failing assertion and real monitor source dependencies. Confirm removing/unselecting only the unrelated retryable network-error fixture leaves the MP4 hold-refresh path and expected monitor entry active; otherwise stop BLOCKED rather than relaxing the assertion.
- ALLOWED FIX: Create a NEW separate evidence/test-owned directory, preserve preexisting runner and evidence files byte-for-byte. Copy the previously fixed runner, and modify only the selected hold-refresh test's fixture construction to exclude or make noneligible the unrelated `synthetic-network-error` record without changing production retry semantics; do not change shared fixture behavior for other tests. Prefer an isolated record-set consisting of the explicit failed MP4 record and necessary inert metadata. Preserve all original state-file byte-hash, memory, queue, file, fragment, and error assertions; add only test-only path-reached/invariant observations that protect against a false PASS if appropriate.
- SINGLE EXECUTION: Use same verified Python 3.10 offline isolation; inspect syntax/AST and selected case count before running. Execute only `RetryConcurrencyGroup.test_04_explicit_failed_mp4_job_is_held_by_startup_admission` **ONCE** with real frozen candidate owns_task_record, _eligible_job, auto_retry_monitor, durable persistence and queue decision boundaries. Assert monitor iteration actually executed (not disabled or bypassed), failed MP4 task remains in failed/held state and unqueued, entire test-owned `.tasks.json` and queue bytes remain invariant, fragments/output untouched, no unexpected caught exceptions. Fail-fast on any failure, missing proof, mismatch or unexpected additional producer action. No retries, no other A/B/C cases, no legacy/focused suite runs.
- PROHIBITED: No runtime `app.py`/`teddy_mp4_queue.py`/`teddy_download_safety.py` edits, no canonical product/test code publication, no old evidence/dirty worktree changes, no safety-assertion weakening, no mock of actual monitor/hold/queue/storage safety boundaries; no Docker, permissions, network/packages, deploy/build/restart; no real download, FFmpeg, operating tasks/queue/settings, GANA/legacy jobs, TS/MP4/partials, NAS/Jellyfin, Writer socket/code/tests, Stage11, Gluetun or Selkies actions.
- REPORT: TEST_FIX and TEST_FIXTURE_ISOLATION, HOLD_REFRESH_PATH_REACHED, CURRENT_RUNTIME_FAILED_JOB_HOLD, ONE_TEST_RAN/PASS/FAIL/ERROR, UNEXPECTED_CAUGHT_ERRORS, old/new test hashes, old/result evidence hashes, source before/after hashes and protected file/queue bytes. Preserve prior 16 PASS as historical scope, not rerun. `PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED`; `FULL_REGRESSION=INCOMPLETE` while persistent directory-fsync crash durability and independent operational gates remain unverified.
- NEXT_DECISION: Review just this test's new evidence; separately authorize crash-durability or deployment-preflight work if wanted. No automatic progression.

## 2026-10-23 — Group C failed-job-hold refresh isolated single-test result

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- This records the separately approved test-fixture-only correction and exactly one rerun. The prior failure and all prior evidence remain preserved; no product/runtime code or canonical test code was changed or published.
- `FIXTURE_ISOLATION=PASS`: A new test-owned copy of the previously corrected runner changed only the selected test fixture to exclude the unrelated retryable synthetic network-error job. The shared fixture and other three Group C test bodies were unchanged. A synthetic fragment and pre-existing output sentinel were included to check preservation.
- `HOLD_REFRESH_PATH_REACHED=YES`: The real extracted `auto_retry_monitor` completed exactly one scan iteration; candidate `owns_task_record` returned true and candidate `_eligible_job` returned no eligible job for the explicit failed MP4 record. The held MP4 job was not enqueued.
- `CURRENT_RUNTIME_FAILED_JOB_HOLD=PASS` for this single isolated candidate test. Existing assertions passed for the failed job's in-memory record, full `.tasks.json` bytes, queue-record bytes, empty runtime download queue, no persistence commits, and unchanged fragment/output sentinel hashes.
- `STATE_FILE_UNCHANGED=YES`; `QUEUE_UNCHANGED=YES`; `FRAGMENTS_UNCHANGED=YES`; `UNEXPECTED_CAUGHT_ERRORS=0`.
- Exactly one test ran under Python 3.10.22 using `python -m unittest -v group_c_retry_concurrency.RetryConcurrencyGroup.test_04_explicit_failed_mp4_job_is_held_by_startup_admission`: `TESTS_RUN=1`, PASS=1, FAIL=0, ERROR=0, exit code 0.
- Test copy: `/tmp/dldws001-mp4-hold-refresh-isolated-20261023-cucg7uti/tests/group_c_retry_concurrency.py`, SHA-256 `5e19f59c41cbca0d70684b958e3769fac7d1f964f0db1da1c24a4740b6f27d30`. It was copied from the prior runner SHA `ca64b4b90d4d9c96ea4aa6c2edcc60d2cca9497e4edef4c8f6806a8b6b36f92a`. Evidence `result.json` SHA-256 `1d65228213d6c2d05f9b605e4206b08b00e4039a947c39fade03e040ea16d044`; log SHA-256 `f62abf823fe6c1c2b916fdbe0426c72f6b7b3c164c989edadfc78a57950ddc56`.
- Frozen runtime SHA-256 remained unchanged: `app.py` `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`; `teddy_mp4_queue.py` `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; `teddy_download_safety.py` `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. `ORIGINAL_EVIDENCE_PRESERVED=YES`, including the prior failed result SHA-256 `5f6857cbec5085ff039eebeb8553d958266c2580f9c6b79a431019d8b990c54f`.
- `FULL_REGRESSION=INCOMPLETE`: persistent directory-fsync crash durability and independent operational-readiness gates remain unverified. `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `DEPLOYMENT_GATE=BLOCKED`. No further tests or operational actions were performed.



## SEPARATE USER-APPROVED CHECKPOINT — isolated directory-fsync failure and crash-durability investigation (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- APPROVAL: User explicitly authorized only isolated investigation and verification of persistent **directory fsync failure / crash durability** after completion of the 1/1 failed-job hold-refresh test. Do not infer approval for implementation fixes, runtime changes, hardware power interruption, production build/deploy or live state manipulation. This checkpoint remains a shared DLDWS-001 documentation task; Writer participation is coordination only, not Writer socket testing.
- BASE: repository `ssikgun/missav-dlp-web`, canonical branch `teddy-subtitle-stage11`, base commit `070f2844d9f5b9b87316aaed51148a9a68c9955f`. Preserve common/workstream approved contracts, routing registry, existing active task IDs/status and normalized historical metadata.
- TARGET: isolated current MP4 candidate `/tmp/dldws001-mp4-startup-safety-20261022/`; frozen `app.py` SHA-256 `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`, `teddy_mp4_queue.py` SHA-256 `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`, `teddy_download_safety.py` SHA-256 `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. Exact existing persistence 11-case evidence `/tmp/dldws001-mp4-startup-safety-20261022/evidence/persistence-repair-3_smdk0f/` recorded result SHA-256 `db0926d46237764084f5905f23d3b9e369298835a710831e251ce844c4bc1677`; latest hold-refresh evidence `/tmp/dldws001-mp4-hold-refresh-isolated-20261023-cucg7uti/result.json` SHA-256 `1d65228213d6c2d05f9b605e4206b08b00e4039a947c39fade03e040ea16d044`.
- KNOWN GAP: earlier injected failure of directory `fsync` in state persistence rejected admission and restored prior observable in-process task/file/queue state, but **post-power-loss directory entry durability is UNKNOWN**. Successful Python unittest/assertion and a process kill cannot by themselves prove persistence across true power loss or storage controller/cache failure.
- PREFLIGHT: Confirm physical working directory, Git root/branch/origin/current remote SHA/dirty files; read root AGENTS, common contract/routing, downloader and discovery-writer-safety contracts/active files and relevant current handoff. Check source/before hashes, old evidence preservation, concrete persistence implementation and test coverage (temp write, data fd fsync, atomic replace, directory fd fsync, cleanup/rollback) before selecting new work. Confirm test ownership and non-interference. If safe isolation, exact source provenance or authorization fails, stop with BLOCKED, not an improvisational workaround.
- ALLOWED READ-ONLY ANALYSIS: map real failure point(s), ordering/durable transaction boundaries and established guarantees for the current candidate; identify whether failures can leave old/new/missing/corrupt state, orphan temp files or inconsistent queue/ownership; distinguish app-level rollback, process crash, OS crash, storage crash, and actual power loss. Use existing 11-case evidence; do not rerun passing suites.
- ALLOWED LIMITED TEST: only if analysis identifies a concrete untested property, add **test-only** isolated synthetic fixture(s) under a fresh unique evidence dir and execute the minimum scoped cases **once per approved selected case/group**, with fail-fast on first unexpected failure. May simulate fsync OSError, partial durable commits, restart/reload of test-owned state, and bounded disposable child-process termination (only after demonstrating no real service or protected files involved); no real power off/reboot, live filesystem unmount, host signal, disk exhaustion, storage fault injection or production crash. Use actual candidate persistence code/decisions; do not mock the safety decision or falsely claim disk persistence from test stubs. Record actual calls reached, exceptions propagated or rejected, file bytes and SHA state/queue/fragment before/after, and orphan temp state. Do not silently swallow unknown exceptions.
- PROHIBITED: no product code changes, canonical product/test publication, original fixture/evidence modification, broad old suites (13/23/12/11/6/17), actual downloads, FFmpeg, Docker/Compose build/deploy/restart/permission work, host stop/reboot/power cycle, operating task/queue/settings/media/NAS/Jellyfin/partial/MP4/TS operations, GANA-3223 or historical jobs, Writer socket/code/test/services, Stage11, Gluetun, Selkies, packages/network workarounds, governance router/contract/CI changes. No cleanup of pre-existing or dirty user files; only new test-owned assets subject to evidence-preserving cleanup.
- ACCEPTANCE: Explicitly classify `DIRECTORY_FSYNC_FAULT_PATH`, `IN_PROCESS_ROLLBACK`, `PROCESS_RESTART_RECOVERY`, `CRASH_DURABILITY`, `QUEUE_STATE_CONSISTENCY`, `PROTECTED_BYTES_PRESERVED`, each PASS/FAIL/INCOMPLETE/UNKNOWN **according to precisely exercised failure model**. Include one-page failure-window matrix, actual test count and logs, hashes and failure path observers, residual uncertainty, any concrete product defect, and minimally scoped proposal (not implementation) if needed. Process-level/fixture PASS must not yield power-loss `CRASH_DURABILITY=PASS`; classify UNKNOWN if unprovable. Retain prior green results as historical, do not inflate `FULL_REGRESSION`. Product/runtime SHA unchanged and all previous evidence retained; `PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED` irrespective of outcome.
- NEXT_DECISION: Review findings to choose whether a separate minimally scoped correction/verification or an operational preflight is necessary. No automatic follow-on, product publishing, build or deployment.


## 2026-10-23 — DLDWS-001 directory fsync fault/reload verification result

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- REVIEW: The frozen retry transaction stages and verifies a same-directory temporary state file, fsyncs file data, preserves the prior inode through a recovery hard link, atomically replaces the task file, fsyncs its parent directory, then admits to the in-memory download queue. On failure after replacement it restores the in-memory task and attempts to restore the prior file; uncertain rollback returns a manual-reconciliation error and refuses queue admission. General save_tasks() remains a separate non-fsync path and was not changed.
- DIRECTORY_FSYNC_FAULT_PATH=PASS; IN_PROCESS_ROLLBACK=PASS for observable memory/bytes/inode; PROCESS_RESTART_RECOVERY=PASS for a fresh Python process loading the same live filesystem; CRASH_DURABILITY=UNKNOWN.
- QUEUE_STATE_CONSISTENCY=INCOMPLETE: the synthetic in-memory download queue remained empty; no pre-existing durable MP4 journal was included in this new failure fixture. Prior failed-job hold evidence is retained separately.
- PROTECTED_BYTES_PRESERVED=YES for the synthetic task file, fragment, existing-output sentinel, and prior evidence. No retry temporary file remained. TESTS_RUN=1, PASS=1, FAIL=0, ERROR=0, UNEXPECTED_CAUGHT_ERRORS=0. The three frozen runtime SHA-256 values remained unchanged.
- FULL_REGRESSION=INCOMPLETE; prior persistence 11/11 and failed-job-hold 1/1 results were reused, not repeated. CRASH_DURABILITY remains UNKNOWN; first parent-directory fsync after recovery-link creation, unlink-failure cleanup, and a present MP4 journal in this exact fault scenario remain coverage gaps.
- PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED. No product/test source or service was changed.
- EVIDENCE: `/tmp/dldws001-mp4-fsync-restart-20261023-xly07iqy/`; test SHA-256 `9aed6a42b45763ef56e53208ead3da85a8669a219601824381400555d4d016dd`; result SHA-256 `eea8f64d323373ee120c2aa25db691a8350cad6bf4fd289e636b7d51cb74ff42`; failure-window matrix SHA-256 `865cbd3286a1a3ae9bf8d35f8b3dca392f9e341d45b5c0dead5ff4f3010056e0`.
- NEXT: No automatic progression. True post-power-loss durability and any product change require separate review/approval.


## SEPARATE USER-APPROVED CHECKPOINT — isolated generic save_tasks atomic persistence correction and focused tests (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- USER AUTHORIZATION: After the isolated directory-fsync fault/restart report the user explicitly approved **minimum isolated-candidate correction of general `app.py save_tasks()` persistence plus focused offline regression**, with no canonical product-code publication or live deployment. This authorizes source changes in an isolated candidate and necessary test-only fixtures only; it does not authorize changes to existing workstream contracts/design, production, original evidence, Writer socket/code, Stage11, or other assets.
- BASE/PROVENANCE: `ssikgun/missav-dlp-web` canonical `teddy-subtitle-stage11` head `1446fbb464404e256b5d6587dfa02e689cab3ab7`. Root `AGENTS.md`, common contract/router, downloader and discovery-writer-safety active contracts v1.0.0 and shared DLDWS-001 must be checked against the current remote head and actual local worktree before work. Read relevant CURRENT_HANDOFF. Preserve historical approval/failure evidence and exactly one set of unquoted ACTIVE_WORK metadata fields.
- FROZEN INPUT: isolated candidate `/tmp/dldws001-mp4-startup-safety-20261022/`, verify candidate `app.py` SHA-256 `bbf306ef39cd57c63a09a672624cc243ef58fa99716f15bd78d3c6dbd2dccba3`, `teddy_mp4_queue.py` `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`, `teddy_download_safety.py` `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. The canonical `app.py` around the `save_tasks()` definition uses `open(TASKS_FILE, 'w')`, `json.dump()` and broad swallowed `Exception`, and is called by load/start/success/cancel/error/auto-retry/manual-retry/create/delete. Confirm isolated candidate behavior and call-site paths instead of assuming canonical is byte-identical.
- OBJECTIVE: Preserve the existing task JSON format and workflow while replacing unsafe truncate-and-silent-write with checked atomic same-directory persistence, as much as possible reusing verified existing transactional/safe-write helpers without circular imports or collision with existing queue admission. Surface failures to the relevant caller; no silent success or queue enqueue after a failed required durability write. Preserve explicit failed MP4 hold, ownership, global MP4 lock, no-clobber, resume and cancellation boundaries. Do not alter configured concurrency or change ordinary operation except necessary failure handling.
- MANDATORY READ-ONLY DESIGN/PREFLIGHT: inspect real `save_tasks` and every call site under current candidate, `load_tasks` and retry monitor, lock ordering (`_tasks_lock`, `queue_admission_lock`, disk/MP4 locks), existing safe persistence helper and dependency structure; map file/directory write, flush, fsync, replace, cleanup, status rollback/admission semantics. If a correctness-preserving fix requires a broader queue/state or task ownership policy change, conflicts with the contract, or crosses protected Writer/Stage11 scope, stop and report proposed alternatives for user decision; do not silently implement a redesign.
- ALLOWED IMPLEMENTATION: change only the isolated candidate copy of `app.py` and freshly created isolated TEST-ONLY fixtures necessary to verify a narrowly scoped `save_tasks()` correction; touch another product file only if separately authorized. Use temp file in same directory, JSON-serialize without truncating the live file, verify flush/file fsync, atomic replace and parent-directory fsync, preserve existing path/permissions where required and protect preexisting output. Failed writes must be reported/propagated or safely handled and must not falsely return task/queue admission success; classify post-replace uncertain durability as UNKNOWN/manual reconciliation where necessary rather than asserting rollback certainty. Do not weaken guards or swallow errors.
- FOCUSED TESTING: create new evidence directory, record exact hashes and protected inventories before and after. With test-owned paths/queue/state, check successful save/load, serialization and open/partial-write/flush/file fsync/replace/directory fsync failures, ENOSPC, preservation of previously valid .tasks.json, no stray temp files, checked error propagation, failure/paused/cancelled states and queue-admission order; actual paths must execute, exceptions must not be hidden. Examine targeted concurrent saves and lock ordering if safely possible. Use minimum selected isolated tests once per selected test/group with fail-fast; do NOT rerun prior 13/23/12/11/6/17 grouped suites or real downloads. A process-reload PASS is not power-loss durability PASS.
- PROHIBITIONS: no canonical product/test commit; no changes to `teddy_mp4_queue.py`, `teddy_download_safety.py`, existing protected candidate files/evidence aside from the explicitly allowed isolated app.py, or original failures; no live Docker/Compose/build/deploy/restart/socket permission, actual media/download/NAS/Jellyfin work, GANA or legacy-job retry, real tasks/queue/settings/TS/MP4/parts mutation, Writer socket/code/test/services, Stage11, Gluetun, Selkies, new packages/network bypass, governance contract/router/CI edits, broad cleanup. Writer participation is shared-task coordination only.
- ACCEPTANCE/REPORT: `SAVE_TASKS_ATOMIC_FIX`, `SAVE_FAILURE_PROPAGATION`, `QUEUE_ADMISSION_ON_PERSISTENCE_FAILURE`, `EXISTING_BYTES_PRESERVED`, `NORMAL_SAVE_LOAD`, `FOCUSED_REGRESSION`, run/pass/fail/error counts, unexpected swallowed exceptions, all observed paths and remaining gaps, before/after candidate app.py SHA-256, untouched queue and safety module SHA, prior evidence preservation, new evidence/result JSON and hash. Clearly distinguish proven process/in-process behavior from `CRASH_DURABILITY=UNKNOWN` and remaining durable MP4 journal gap; do not declare full regression or production readiness based on a focused PASS. `PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN; DEPLOYMENT_GATE=BLOCKED` regardless.
- NEXT_DECISION: Review narrow candidate fix and focused results; separately authorize any additional product implementation, canonical source publication, operational preflight or deployment. No automatic next step.
## 2026-10-23 — DLDWS-001 general task-state save atomicity isolated result

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- The separately approved checkpoint changed only the isolated candidate `/tmp/dldws001-mp4-startup-safety-20261022/app.py`; no canonical product/test code was published. The candidate now serializes before touching the live state file, stages and fsyncs a same-directory temporary file, preserves the prior file by verified hard link, atomically replaces, verifies readback, fsyncs the directory, and attempts restoration on post-replace failure. Persistence exceptions propagate instead of being silently swallowed.
- `SAVE_TASKS_ATOMIC_FIX=PASS`; `SAVE_FAILURE_PROPAGATION=PASS`; `EXISTING_BYTES_PRESERVED=YES`; `NORMAL_SAVE_LOAD=PASS`. Fault injection reached serialization, temp open, partial write, ENOSPC write, flush, regular-file fsync, first directory fsync, pre-rename replace, replace-reported-after-rename, and post-replace directory-fsync paths. Existing bytes/inode and the test-owned output sentinel remained unchanged for failed saves; owned temp/backup names were absent after recoverable failures.
- `QUEUE_ADMISSION_ON_PERSISTENCE_FAILURE=PASS` for the actual candidate `teddy_routing.enqueue_download` function and statically reviewed resume path: a save exception stopped control before queue insertion and no success response was returned. The failed new-download request did leave its newly created `대기 중` record in volatile memory while the durable file stayed unchanged and the queue remained empty; this is recoverable on process reload but can appear as a stuck task until reconciliation. The isolated correction does not roll back every caller's earlier in-memory mutation; broader call-site transaction handling remains a separate review item.
- Thread-level concurrent saves (two writers) produced one valid complete JSON state without deadlock. `_tasks_lock` ordering was retained; explicit and automatic retries still use the existing `persist_retry_state_and_enqueue` transaction and were not changed.
- `TESTS_RUN=13 / PASSES=13 / FAILURES=0 / ERRORS=0`; `UNEXPECTED_CAUGHT_ERRORS=0`. Existing historical suites were not rerun. `CRASH_DURABILITY=UNKNOWN`; `FULL_REGRESSION=INCOMPLETE` because this was a focused candidate suite, and process/host crash durability, directory-entry persistence after physical power loss, and broader worker failure behavior were not tested.
- Candidate runtime SHA-256: `app.py=f2ffdc1542f1203e7c533bf0116d617bb9f7d2a9d9fb937455b75f17d640244e`; unchanged `teddy_mp4_queue.py=cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; unchanged `teddy_download_safety.py=8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`. All 94 pre-existing evidence files remained hash-identical (manifest SHA-256 `64c6266f73e66a55e83b1be978538879af1cf0e87b9c4c9ffbe7a0b3cdf76398`). Evidence: `/tmp/dldws001-save-tasks-atomic-20261023-1nt7i1km/`; test SHA-256 `6dec82d47a68fc5270548966cb5e7b142c85c6cab04f62a8c64e065712f0ff90`; result SHA-256 `b3717c4aea5067abaeb4524223b461c8adc56b676ba803eeaafdafa348aeb9cd`; final evidence SHA-256 `deda4efe4278c936befbac3ae0f451833e9c648876feeda8de7b6d9593561a10`.
- `PRODUCTION_CHANGED=NO`; `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`; `DEPLOYMENT_GATE=BLOCKED`. No Docker, production task/data, Writer, Stage11, or external media service was touched. This candidate PASS is not operational readiness or canonical publication.
- NEXT_DECISION: Review the volatile-task-on-save-failure limitation and focused candidate diff; separately authorize any caller-level rollback work, further tests, canonical publication, or operational action.


## USER-APPROVED URGENT CHECKPOINT — diagnose live MP4/NAS pipeline regression read-only (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- USER INTENT: Restore previously working download→serialized one-at-a-time MP4 conversion→NAS publication urgently after widespread failure affecting new jobs; user authorized urgent action/requested resolution, but this checkpoint authorizes only **read-only causal diagnosis and preparation of an exact recovery plan**. It does NOT authorize production deployment/restart, task-state edits, existing-job replay, NAS changes, Docker socket/privilege bypass, fixes outside separately approved isolated patches, or destructive recovery. Do not misinterpret urgent wording as overriding earlier explicit safety boundaries.
- CANONICAL: `ssikgun/missav-dlp-web`, branch `teddy-subtitle-stage11`, preapproval head `e9981e7bc22485560adf97efb7b6d11b6b52ae49`, DLDWS-001 shared across downloader and discovery-writer-safety, contracts 1.0.0. Root AGENTS, common contract/router, both selected contracts/ACTIVE_WORK and relevant CURRENT_HANDOFF must be confirmed at the latest SHA; verify actual local pwd/root/branch/origin/dirty state. Historical NEXT entries are not approval.
- VERIFIED LEAD: Prior live investigation of GANA-3223 on observed image `sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8` showed the actual HLS MP4 (~2,353,735,715 bytes, ffprobe PASS) existed but `_complete_job()` called `_local_outputs()` and wrongly required a missing `.<task_id>.ytdlp-home` folder. A minimal isolated fix at `/tmp/dldws001-gana3223-hls-result-fix-20261022/teddy_mp4_queue.py`, SHA-256 `593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730`, previously passed 13 offline smoke groups. It was not published or deployed. DO NOT infer other new jobs failed for the identical reason absent per-job evidence.
- OTHER LEADS: On 2026-10-20 one Downloader-only production deployment of image `sha256:83322ee82e736b5ba026b8d98d5709b9685ca9c6b051c2a7f4c7b9bf8d058573` was recorded; REAL_DOWNLOAD_TEST=NOT_RUN and REAL_MP4_TEST=NOT_RUN. Later live image was observed as `7200290e...` but freshness unknown. On 2026-10-22 later overlay rollout was BLOCKED by Docker API permission denied, missing current backup/manifest/live Compose and Writer safety evidence. GANA's failed task versus sealed `output_ready` MP4 queue record can trigger unsafe automatic startup replay. Old four ENOSPC errors are separate and require preservation.
- READ-ONLY FIRST: Via actual authorized Proxmox/CT108 operator context (never assume Codex LXC has Docker access), verify exact CT identity and Docker daemon permissions without bypass; inspect `missav-dlp-web` live container/image/config identity; recent relevant MP4-stage/queue/NAS logs with credential, URL and token redaction; bounded task IDs/status/mp4_queue_kind/stage/local_result presence, queued/running/failed counts; sealed queue job stages for the GANA case and a representative NEW affected job; disk capacity/inodes and global MP4 lock/worker liveness without altering locks; whether a validated MP4 is local and whether NAS publication is blocked. Preserve current `.tasks.json`, queue journal, MP4, TS, .parts and any old GANA outputs exactly. Distinguish missing/inaccessible Docker from application errors; never claim current runtime provenance from old snapshots.
- DIAGNOSE: Produce a one-screen chain showing for at least one new failure: download completed? input fragments intact? conversion attempted? local MP4 generated/validated? `_complete_job` result collection failed? NAS publication attempted? Determine whether the same HLS/ytdlp-home defect applies, or if separate capacity, lock, output ownership, recovery, network or NAS blocker exists. Clearly separate proven facts from hypotheses and partial evidence. Identify minimal patch set (prefer already-tested HLS-only change) and *exact operational gates* needed for safe user-approved rollout, including backup and GANA startup replay handling. No speculative rewrite.
- PROHIBITED: No Docker builds/up/down/restart, `docker exec` changes, task requeue/auto-retry operations, app/queue/settings/media/NAS/Jellyfin edits, GANA/legacy recovery, service reload, permission escalation, socket chmod/chown, removing lock files, altering Writer/Stage11/Gluetun/Selkies, product-code canonical publication or changing contracts/router/governance CI. Existing isolated candidate evidence remains immutable. If Docker access is denied, record blocker and request the minimal READ-ONLY operator output rather than looping or bypassing.
- REPORT: `CURRENT_LIVE_IMAGE`, `LIVE_DOCKER_ACCESS`, `NEW_JOB_FAILURE_CHAIN`, `HLS_OUTPUT_BUG_IN_LIVE=YES/NO/UNKNOWN`, `GANA_STARTUP_REPLAY_RISK`, `MP4_LOCK_STATE`, `NAS_PUBLISH_STATE`, `DISK_CAPACITY`, `PATCH_ALREADY_TESTED`, and `NEXT_SAFE_OPERATION`. Count examined jobs and source evidence. `OPERATING_WRITES=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN` unless a separate user-approved execution checkpoint is registered in all affected workstreams. Do not postpone with additional unrelated unit tests.
- NEXT_DECISION: Immediately present concise evidence-based resolution proposal (minimal patch/image build/isolated preflight, controlled startup replay handling and one harmless user-approved fresh job E2E verification) for separate explicit deployment/recovery authorization. Do not claim this read-only task repairs operations.


## SEPARATE USER APPROVAL — GANA-3223 validated existing-MP4 completion and NAS publication (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- USER DECISION: The user explicitly approved **GANA-3223 ONLY**: verify its **already-produced** MP4 and, once verified safe, finish that existing job normally and publish its validated artifact to NAS, without redownloading or removing the original local MP4/TS/fragments. User urgently wants the download→one-at-a-time MP4→NAS pipeline restored. This one-job publication approval does NOT approve processing the four earlier failed jobs, publishing unverified artifacts, resetting/recreating an image/container, arbitrary retrying, modifying Writer/Stage11, overriding an existing NAS target, deleting local files or ignoring existing deployment gates. Do not confuse this with an unconditional deployment approval.
- IDENTITY / BASIS: user-visible item `GANA-3223`, task UUID `088a91a7-701f-45d1-a38e-5e1c92cd1f56`, current task error `mp4_stage=failed`, `mp4_queue_kind=hls`, no local result path. In live CT108 read-only operator evidence on 2026-10-23, `missav-dlp-web` image `sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8` running with no restart; mounted host and container `.tasks.json` SHA-256 `b287727a103c6b44a99aebf2394efa1af59a990a834caf584787eb664ef1657a`, last mtime 2026-10-22 18:59:50 KST. Exactly five failed tasks; four older tasks protected, GANA last. The `.teddy-mp4-queue` directory has one 173206-byte sealed HLS record in `output_ready` with mtime 2026-10-22 18:59:50 KST; attempt directory contains zero files, no active ffmpeg shown. These facts do not themselves prove queue/task identity or whole-MP4 integrity. Host filesystem ~25 GB available. Protect all protected assets unchanged until the preflight actually proves safety.
- ROOT CAUSE AND AVAILABLE FIX: Previous read-only investigation attributed GANA failure after a completed HLS MP4 (2,353,735,715-byte, ffprobe PASS on 2026-10-22) to `_complete_job` expecting nonexistent `.<task_id>.ytdlp-home` for HLS. Frozen isolated HLS-only fix: `/tmp/dldws001-gana3223-hls-result-fix-20261022/teddy_mp4_queue.py`, SHA-256 `593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730`, 13 offline smoke groups PASS; not deployed, and not full real-media/production proof. Actual 2026-10-23 operator container image remains old.
- SAFE GATES BEFORE ANY WRITE: Verify true CT108 Docker identity/live image/code fingerprint and the currently loaded queue worker, exact SHA and identity binding among UUID/task, sealed HLS journal, output path and on-disk file, no symlinks/escape, hash/size/ffprobe/media consistency and source fragment retention, output-stage/ownership/lock validity, no concurrent media handling. Inspect NAS configured destination through existing authorized read-only access: target absence, no same-name or same-content collision, no pre-existing partial/complete target or other title owner, capacity/permissions and final publication semantics. Verify baseline backup/restoration strategy that preserves all *current* state after 2026-10-20 and live Writer/Compose compatibility and image rollback as applicable; never rely on stale pre-GANA backup alone. If source video validation or exact target mapping fails, stop BLOCKED; no blind `scp`, `mv`, manual database/status edits, or fabricated completion marker.
- STARTUP HAZARD: The current failed task vs sealed queue `output_ready` record is known to be replay-eligible at container startup. Therefore do not restart/redeploy even just to apply the HLS fix unless a separately approved exact one-job startup-recovery control demonstrably prevents *any* unauthorized GANA or older-task processing, covers preservation/integrity and passes all operational preflight gates. Do not assume stopping or renaming the journal is safe. Writer socket, Gluetun, Selkies and Stage11 remain protected.
- CONDITIONAL AUTHORIZED ENDPOINT: After all gates PASS and a safe verified normal pipeline route is established, a **single** no-overwrite NAS final publication and matching verified GANA completion-state transition is approved. Any process that cannot isolate this exact artifact and guarantee other jobs unaffected must stop and report a precise additional approval/implementation requirement. No forced converter rerun, duplicate file, cleanup/partial deletion or extra NAS writes. File/source fragments and original existing MP4 remain protected until final verified NAS readback and explicit separately approved cleanup.
- NOW: Read-only preflight of sealed JSON identifiers/paths/ownership, current MP4 and NAS target, live pipeline and backup evidence; do not execute a mutation on guesswork. If full validation needs expensive full content hashing/stream decoding, use only test-owned read operations and report confidence boundaries; no source modifications. Distinguish what was verified previously from live re-verification. HLS correction and selective startup replay changes require separate explicit implementation/release approval if not already provided for that exact operation; never silently broaden this one-target publication decision to a general image rollout.
- ACCEPTANCE: `GANA_TASK_QUEUE_BINDING=PASS/FAIL/UNKNOWN`, `GANA_MP4_INTEGRITY=PASS/FAIL/INCOMPLETE`, `NAS_TARGET_NO_CLOBBER=PASS/FAIL/UNKNOWN`, `STARTUP_REPLAY_SAFETY=PASS/FAIL/UNKNOWN`, `BACKUP_AND_ROLLBACK_READY=PASS/FAIL/INCOMPLETE`; only if all necessary gates pass and actual authorized one-shot operation is performed, report `GANA_NAS_PUBLISHED=PASS`, preserved old local bytes and final task state/recipient readback. Otherwise `GANA_NAS_PUBLISHED=NOT_RUN`, explain blocker. `DEPLOY=NOT_RUN` until separate release authorization. Keep other four failures, live downloads, stage11, Writer, Gluetun, Selkies untouched.
- NEXT_DECISION: Choose the smallest verified runtime correction and startup control needed to enable the specifically approved GANA publication, and verify one new real download→MP4→NAS path under a separately approved safe operating canary. No auto-progression from documentation or synthetic tests.


## EXECUTION RESULT — DLDWS-001 GANA-3223 safe recovery preflight (2026-10-23)

- `GANA_RECOVERY_PREFLIGHT=BLOCKED`; `NAS_NO_CLOBBER=INCOMPLETE`; `LOCAL_MP4_PRESERVED=YES` and `FRAGMENTS_PRESERVED=YES` only as “Codex made no writes” (no live re-read); `TASK_QUEUE_CONSISTENCY=BLOCKED`; `STARTUP_REPLAY_SAFETY=BLOCKED`; `GANA_NAS_PUBLISHED=NOT_RUN`; `NORMAL_NEW_DOWNLOAD_PIPELINE=INCOMPLETE`; `PRODUCTION_CHANGED=NO` (no Codex production action; live state not rechecked); `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.
- Source review used only the preserved 2026-10-22 operator snapshot, not a live CT108 connection. The old queue code's HLS `_local_outputs()` requires the absent yt-dlp home; the HLS fix candidate (`593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730`) remains unapplied. `_recover()` changes an `output_ready` task to a waiting state and the worker can process it. The normal publish callback also invokes fragment and queue cleanup; the SSH publisher deletes the local source after publishing. These behaviors are incompatible with this recovery's preservation and startup-safety requirements.
- No available in-process route coordinates task memory, `.tasks.json`, and the MP4 journal for this one record; an external file write could race or be overwritten by the running app. This environment has no CT108/PVE/NAS connection, so current task/queue/MP4/NAS/backup/lock state was not rechecked. No NAS or local-file operation was performed, and no recovery tool was prepared because it could not safely finalize without violating these invariants.
- Evidence: `/tmp/dldws001-gana-recovery-preflight-20261023-codex/result.md`, SHA-256 `0b1ed3f8db9179f233a098e6a56c79622304ac1782bafa9987fa021a86f623c7`. Minimum next step: separately authorize a narrowly scoped in-process or explicitly quiesced completion path that coordinates queue/task locks and durable state, blocks replay during the transition, registers NAS with verified no-clobber semantics, and preserves the local MP4/TS/fragments; separately authorize any image/service change needed to make that path available. Fresh read-only CT108/NAS/backup evidence is also required before external writes.

## USER-APPROVED EXECUTION CHECKPOINT — DLDWS-001 downloader-only HLS fix and controlled service rollout (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety. This checkpoint supersedes prior read-only/NOT_DEPLOY restrictions **only for this exact authorized scope**; all unrelated contract protections remain active.

- **EXPLICIT USER AUTHORIZATION (2026-10-23)**: Implement and verify the minimal HLS MP4 completion fix; prevent automatic replay of any prior failed task/journal (especially GANA-3223 failed-task + sealed `output_ready` contradiction) on startup; prepare trustworthy backups of current state/config and a rollback plan; if the complete live preflight passes, build and deploy **only** the Downloader `missav-dlp-web` service/container using the exact verified runtime manifest; check real operation with **one** authorized new download through HLS→globally serialized MP4 remux→no-clobber NAS publication→durable complete task state. User-approved download concurrency remains `max_concurrent=4`; MP4 remux one job globally at a time, independent of download concurrency. This is actual conditional build/release/restart and a one-job canary authorization, not just another read-only study.
- **SCOPE**: Downloader HLS output-result collection must no longer look for `.<task_id>.ytdlp-home`; HLS must accept the single validated main MP4 and yt-dlp keeps its sidecar/home rules. Reuse frozen isolated HLS candidate `/tmp/dldws001-gana3223-hls-result-fix-20261022/teddy_mp4_queue.py` with SHA-256 `593b3ad77f50e2af64589d84a005fad5ce79495e4280011f3e240a6961ba9730` (13-group offline smoke PASS), after verifying its provenance, compatibility and narrow diff against **actual deployed** `/app` overlay, not incorrectly replacing it with historical canonical raw code. Add minimal generic startup recovery hold: a failed/error/cancelled/completed task with a sealed journal is never implicitly returned to eligible queue/published/retried/cleaned on restart; retain journal/MP4/segments/task and require a separately controlled reconciliation. Hold must engage **before** any startup worker can pick a job and must survive the full release/restart. Do not hardcode GANA or any other title/UUID into product code.
- **LIVE-ONLY PRECONDITIONS**: Verify from the authorized **Proxmox/CT108 operator context** (do not bypass Docker permissions): actual directory/Git root/branch/remote SHA, operating service/container/image/Compose and mounts, current task set and hash/mtime, sealed journals/queue locks and process activity, all GANA 2,353,735,715-byte MP4/TS/fragments unchanged and SHA matching sealed output, and old four failures unchanged; check disk, remote NAS directory and absence/collision for *any* canary destination, credentials via redacted key existence only, Writer socket liveness and dependency/Compose compatibility. Verify an **independent current backup** of `.tasks.json`, sealed queue metadata, relevant configs, deployment manifest/image ID and a reliable restore path. Preserve source materials without touching/rewriting them. A stale backup or inability to read current Docker/NAS/Writer identity means STOP before any restart/build-activation; do not use dangerous chmod/chown/socket manipulation or a blind Docker stack up. Existing user-provided read-only live observations are positive evidence, but Codex without CT108 access cannot claim live preflight or execute deployment.
- **SAFETY BEFORE DEPLOY**: Test recovery hold against sealed `output_ready`+failed status, all other terminal statuses and normal new jobs; verify zero old jobs auto-convert/auto-publish/auto-delete and no unintended side effects on Writer; test HLS and yt-dlp behavior narrowly. Back up current runtime code/container/Compose and authoritative state, attest candidate image and only changed module(s), preserve original image for rollback. Prove a safe quiesced, single-Downloader-service replacement route with the exact verified mounts/env/flags (no Gluetun/Writer/Selkies/Stage11 management); ensure restored state cannot accidentally replay on rollback; observe start-up first, before triggering any canary. An uncertain lock/queue/Writer/socket or ambiguous rollback must BLOCK deployment.
- **LIVE CANARY**: Only after startup safety and healthy Downloader are verified, initiate exactly one user-authorized **new** download (user-initiated source URL or pre-agreed harmless test asset); verify local download, one global ffmpeg remux, actual HLS output collection, SSH NAS no-clobber atomic finalization and remote bytes/checksum as supported, durable `완료` task state, and that none of the previous five task records/media/queue artifacts changed. Check true operational NAS code, not stale repo assumptions. NAS writes authorized only for this one new canary and distinct GANA under the separate one-job approval when its isolated safe recovery gates later pass. No speculative mass retries.
- **PROHIBITED**: Never modify/delete/reset/requeue/auto-run the four old failed tasks or GANA, GANA local MP4, old MP4/TS/fragments or old queue records. Never overwrite existing NAS or other completed files, reuse an occupied destination or bypass locks. No blanket cleanup, filesystem restructuring, unrelated services, Stage11 subtitle changes, Discovery DB/Writer socket modifications, secrets exposure, or changes to contract designs. The older separate conditional approval to publish **only GANA** remains valid, but this rollout **does not authorize its replay, cleanup, conversion or unsafe one-off recovery**. Any extra source/local-media cleanup needed solely for the **new** successful canary may follow existing verified normal policy after final NAS proof; no old-job cleanup.
- **IMPLEMENTATION ROUTE**: Isolated verified worktree and reviewable minimal diff; fail-closed if canonical repository source differs from final runtime overlay, required frozen candidate absent/changed, or live dependencies/Compose cannot be established. Preflight/report first; successful bounded tests permit scoped commit/build/deploy under this user approval only after all necessary gates PASS. Record exact image, backup and restoration IDs, pre/post task and journal hashes, tested API/health checks, new canary E2E evidence, regression outcomes in both ACTIVE_WORK files and CURRENT_HANDOFF. Existing technical smoke PASS does not itself prove product PASS.
- **ACCEPTANCE**: `LIVE_PREFLIGHT`, `BACKUP_ROLLBACK`, `HLS_RESULT_FIX`, `OLD_FAILED_REPLAY_HOLD`, `WRITER_COMPATIBILITY`, `IMAGE_BUILD`, `DOWNLOADER_ONLY_DEPLOY`, `FOUR_OLD_JOBS_PRESERVED`, `GANA_ORIGINAL_PRESERVED`, `NEW_JOB_DOWNLOAD`, `GLOBAL_MP4_SERIAL`, `NEW_JOB_NAS_NOCLOBBER`, `NEW_JOB_COMPLETE_DURABLE`, `NORMAL_NEW_DOWNLOAD_PIPELINE`, `GANA_NAS_PUBLISHED`. Each PASS/FAIL/INCOMPLETE/NOT_RUN individually with evidence. If no live CT108 access is available, report `DEPLOY=BLOCKED_NO_LIVE_ACCESS` with precise minimal operator commands; do NOT claim it shipped. If any precondition fails, STOP without deploy/restart/partial production edits.
- **NEXT DECISION**: Once new-product canary is PASS, separately plan the already conditionally authorized preservation-safe GANA-3223 NAS completion without local original deletion; do not let it block new-job normal operation or expand this approval to other four failed tasks.



## EXECUTION RESULT — DLDWS-001 urgent Downloader pipeline normalization (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- The approved HLS correction and generic failed/ambiguous MP4 startup hold have prior isolated synthetic evidence: HLS/yt-dlp 13 groups PASS; startup recovery 23/23 PASS. Candidate hashes were rechecked: queue `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`, safety `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`, app `f2ffdc1542f1203e7c533bf0116d617bb9f7d2a9d9fb937455b75f17d640244e`. Evidence is isolated/historical and does not attest a combined final image or live runtime.
- `HLS_FIX=PASS` and `RESTART_REPLAY_HOLD=PASS` for those isolated tests only. Broader prior full regression remains FAIL/INCOMPLETE: the HLS 13-group subset passed, while auth/queue caught a test-harness NameError; persistence/lock evidence are separate suites.
- `LIVE_PREFLIGHT=BLOCKED`; there is no CT108/PVE/NAS access from this execution. Current container/image, Compose/mounts, live task and MP4 journal state, Writer socket, other services, NAS, and current backup/restore evidence were not re-read. Docker image inspection was denied by `/var/run/docker.sock` permissions; no privilege change was attempted.
- `BACKUP=INCOMPLETE`; `BUILD=NOT_RUN`; `DEPLOY=BLOCKED`; `NEW_DOWNLOAD_E2E=NOT_RUN`; no new image ID exists. Historical production image `sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8` was not freshly verified. `GANA_ORIGINAL_PRESERVED=UNKNOWN`; `OLD_FOUR_PRESERVED=UNKNOWN` because live bytes were not re-read (Codex made no production writes).
- Evidence: `/tmp/dldws001-urgent-pipeline-20261023-codex/result.md`, SHA-256 `705002bf27e1453d24e2300188bec237759b9cde48bce983f5668465ed0c57c6`. No candidate, runtime, task, queue, media, NAS, or service was changed.
- NEXT: obtain fresh redacted read-only CT108 Docker/Compose, task/journal, backup/restore, Writer socket and dependency-service evidence from the authorized operator; only then reassess build/deployment gates. No restart or canary is implied by this result.

## EXECUTION RESULT — DLDWS-001 SSH NAS no-clobber isolated candidate (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- This is a result record under the existing conditional Downloader release approval, not permission to publish product code, build/deploy an image, change a container, write to NAS, or process any prior job. The Discovery Writer Safety workstream participated in shared tracking only; no Writer code, service, socket, or data was changed.
- The hash-pinned source snapshot `/tmp/dldws001-mp4-startup-safety-20261022/teddy_storage.py` matched the user-provided SHA-256 `85194b4acec92619601888fe6d611c26cfdfd63f716b3e66baeb6ff2673a1bd1`. In those exact bytes, `_ssh_publish_completed_file()` contains no executable `mv -f`; the text appears only in a comment. The actual gaps were that a same-hash existing final path was accepted as success and caused local source deletion, and `ln` lacked exact-target (`-T`) semantics for a directory appearing at the final name after the existence check.
- Isolated candidate: `/tmp/dldws001-nas-noclobber-20261023/teddy_storage.py`, SHA-256 `d678abce28a0545d7e9d47633f79cff729c18d7e9436b82c2c31c2921fe914f9`. Only this runtime file was changed. Any existing final path is now a collision; partial-path symlink/special-file checks happen before transfer; final publication uses `ln -T --` for atomic exact-name hard-link creation; local source removal remains after remote final size and SHA-256 verification. Existing HLS/startup files stayed unchanged: `app.py` `f2ffdc1542f1203e7c533bf0116d617bb9f7d2a9d9fb937455b75f17d640244e`; `teddy_mp4_queue.py` `cb583308c4b3a73b4580fb29dd4d0c63899e3d07fa33561bfc9843fb1ddc7649`; `teddy_download_safety.py` `8588cf34936aba6936ab943aaa845919a51e8bd68b58e0c2e5ef87e6eecb830d`.
- Targeted local synthetic test: Python 3.10.22; 11 tests passed, 0 failed/errors. It exercised real local shell `ln -T`, normal publish, same/different-hash final collisions, pre-existing file/directory/symlink, final-name file/directory/symlink races, temp size/SHA mismatch, final SHA mismatch, interrupted transfer, and local source preservation. SSH/rsync transport was simulated against temporary local directories; no NAS or external network write occurred. Test SHA-256 `c2887a11bc91953e3961b88fbbc07dc5901ef6facca6f46e600722ea87388ee8`; result JSON SHA-256 `c01e8f5a772143598140e22dc2950539e60caa898c09c4359beadccf82ec961c` at `/tmp/dldws001-nas-noclobber-20261023/evidence/result.json`.
- `NAS_NO_CLOBBER_CANDIDATE=PASS` for isolated behavior; actual CT108 source/runtime and the NAS implementation's `ln -T` support were not re-read. User-reported build image `sha256:85d4968deef79c1720951d1a5dd8558a17f9318d838762cbe0e5256921d5ad0b`, old running image `sha256:7200290e8af11d9f253a5efd028bf3be2a2757af9049f0bb9e43bd04f821f2d8`, and backup PASS remain user-provided facts, not independently verified here. `IMAGE_BUILD=NOT_RUN`; `PRODUCTION_DEPLOYMENT=NOT_RUN`; `NAS_WRITE=NOT_RUN`; no GANA or prior failed job was transferred/retried/deleted.
- Next gate: on CT108, read-only verify `/app/teddy_storage.py` still hashes to the reviewed source, verify the deployed/base image identity and that the new base contains the three frozen approved files, and query the NAS's `ln --help` through the configured SSH identity to confirm `-T`/`--no-target-directory`. If any check fails, do not build/use this candidate. Only then prepare a uniquely tagged one-file overlay based on the existing image, without changing that image or the running container; subsequent operational activation remains subject to all existing preflight gates and the conditional deployment scope.
## FINAL VERIFICATION — DLDWS-001 SSH NAS no-clobber (2026-10-23)

> TASK_ID: DLDWS-001; STATUS: IN_PROGRESS; CONTRACT_VERSION: 1.0.0; REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety.

- This final 14-test run supersedes the earlier 11-test result in this checkpoint; it adds special-file and task-transition integration cases. The isolated runtime candidate stayed at SHA-256 `d678abce28a0545d7e9d47633f79cff729c18d7e9436b82c2c31c2921fe914f9`.
- Python 3.10.22: `TESTS_RUN=14`, PASS=14, FAIL=0, ERROR=0. In addition to transfer/collision/hash/race coverage, the actual `_publish_pending_task_ssh()` path marked a synthetic new task complete only after verified publication; its collision failure followed `mark_publish_error()` and retained `local_result_path(s)` and local bytes.
- Final test copy SHA-256 `e4bfde0d8e2ea45e85d102e55134df8fc5330a0bf7a3559bf43b7d7b9d20f605`; result JSON `/tmp/dldws001-nas-noclobber-20261023/evidence/result.json` SHA-256 `d77adcabe83625b5c1ea24c2661304ba2310d5fa7344bd445b62bc6167a7136f`.
- A preserved historical smoke copy expects a same-hash pre-existing final to count as success and delete the local source. That assertion now conflicts with the explicit collision policy and was not modified or rerun; update a new test copy before using that historical suite. This does not change the 14 focused-test result.
- Actual CT108 runtime bytes and NAS `ln -T` support are still unverified. No NAS write, image build, production deployment, retry, or production file change occurred. The next gate remains a CT108 read-only source/image check and SSH `ln --help` capability check before preparing a unique one-file overlay.

## DLDWS-001 USER APPROVAL — READ-ONLY DOWNLOADER STRUCTURE AUDIT, PHASE 1 (2026-10-28 KST)

OBJECTIVE: Map canonical root sources, ordered Docker build patches, UI/static steps, final Downloader runtime overlay, and actual container startup; assess evidence-backed duplication, protected boundaries, and a small ordered refactoring plan. The user approves this read-only analysis and its documentation only.

SCOPE: Inspect current canonical sources and relevant previous image/promotion evidence without rerunning prior builds or tests. Use static hashes, AST and call/import tracing as needed. Classify patch and file dependencies including build-time validations and surviving non-overlay effects. Examine Stage9, Stage11 and Stage12 only at Downloader interfaces and ownership boundaries. Report exact first proposed implementation files and acceptance criteria; a future change requires separate approval and affected workstream authorization.

PROHIBITED: No product source, Dockerfile, contract, router, task ID, other workstream, protected tree, prior evidence or candidate changes; no source merging or deletion, image build, repeated tests, production deployment, services, Writer/systemd, NAS/Jellyfin/DB/jobs/queue/media writes, actual downloads or conversions. Preserve all earlier approvals and history.

BASE AND ACCEPTANCE: ssikgun/missav-dlp-web, teddy-subtitle-stage11, preflight remote 84df1da0aeb7bafc414e2aafb414f914131a14c5; DLDWS-001 IN_PROGRESS in downloader and discovery-writer-safety, contracts 1.0.0, common 1.0.1. Historical product promotion 53a156289b40b91e9d109f95f34fefc9958ec19c and image sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31 are evidence, not proof of reproducible future builds or production deployment. Record the same authorization and result in both ACTIVE_WORK files and canonical handoff; verify governance, diff and normal fast-forward/readback. Report conclusions and UNKNOWNs, with PRODUCT_SOURCE_CHANGED=NO, PRODUCTION_CHANGED=NO, DEPLOY=NOT_RUN.

NEXT_DECISION: User reviews the concrete first small refactoring proposal; no implementation or operational deployment is authorized by this audit.

## DLDWS-001 READ-ONLY STRUCTURE AUDIT — RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; SOURCE_OWNERSHIP_MAP=PASS; BUILD_CHAIN_AUDIT=INCOMPLETE; OVERLAY_DUPLICATION=CONFIRMED; CROSS_STAGE_BOUNDARY=PASS (scoped static interfaces and prior evidence only); REFACTOR_PLAN=READY; PRODUCT_SOURCE_CHANGED=NO; PRODUCTION_CHANGED=NO; BUILD=NOT_RUN; DEPLOY=NOT_RUN.

The 21 pre-PWA patch scripts plus PWA script run before the final overlay. Seven Python paths and index.html exist both at root and overlay and have different bytes; all seven Python pairs also have different ASTs. Safety and MP4 queue modules exist only in the overlay. Dockerfile pre-overlay checks test intermediate files; SHA/compile checks follow the overlay. Mixed patches also alter surviving teddy_network.py, teddy_proxy_pool.py, templates/teddy-proxy.js and the generated PWA icon, so no whole patch is approved for deletion. Individual patch necessity and final behavior remain unproven without a future isolated build; historical verified image evidence was read, not rerun. Floating base, uv, SpoofDPI, apt and package inputs prevent a claim of byte-identical future image reproduction.

The concrete first proposed change is Dockerfile only: move the existing post-UI-patching teddy_library_ui_smoke.py invocation from its current pre-overlay location to immediately after the final overlay SHA/compile command; retain the earlier root-stage smoke. In a separately approved isolated Python 3.10 build, the existing smoke must pass on final index.html, all ten overlay manifest hashes must match, existing build checks must pass, and relevant non-overlay Stage sources must remain unchanged. On failure stop; revert the one Dockerfile commit. This checks the actual final UI before source consolidation. It is a plan, not implementation authorization.

A later admin source consolidation needs special care: the current build smoke calls root admin.manual_retry, but the final overlay admin omits it and uses core._teddy_safe_retry_task. Adapt the existing smoke to the actual safe retry interface under separate approval before considering consolidation. Detailed source roles, all patch targets, boundaries and four-step plan are recorded in CURRENT_HANDOFF under DLDWS-001 STRUCTURE AUDIT DETAIL. No Stage9/11/12 product-quality or current production-state claim is made.

## DLDWS-001 USER APPROVAL — MOVE FINAL LIBRARY UI SMOKE AFTER RUNTIME OVERLAY (2026-10-28 KST)

OBJECTIVE: Move only the second existing RUN python teddy_library_ui_smoke.py from the pre-overlay checks to immediately after the unchanged final overlay SHA-256 and Python compile command. Retain the first invocation and all other Dockerfile instructions, tests, patches, product files and source hashes.

APPROVED_SCOPE: Change Dockerfile only in a fresh isolated worktree. Verify two invocations remain, the first stays at its current location, the second follows final overlay verification, patch order and overlay copy/hash/compile/CMD remain byte-identical in meaning, source/Stage hashes are unchanged, and git diff --check adds no warning. After preflight, build one new uniquely tagged isolated Python 3.10 image, with no production network/volume/NAS/DB connection. Preserve prior build checks; verify the ten overlay hashes and that the final UI smoke actually executes after overlay, plus Writer and Stage9/11/12 source boundaries. Record floating build inputs and the isolated image ID. Promote only Dockerfile and the paired active-work/handoff result docs by normal fast-forward if all gates pass.

PROHIBITED: UI/API/source/test assertion changes; moving the first UI smoke or any other build command; modifying/removing patches; Writer/socket/systemd or Stage9/11/12 changes; production Docker/service/data/NAS/Jellyfin/DB/queue changes; image tag overwrite, deployment or restart; candidate/evidence overwrite; contracts, router, task ID, or other workstream state changes.

BASE/ROUTING: ssikgun/missav-dlp-web, teddy-subtitle-stage11, approved base bfc9ebf3bbe5e20da2ecfce84a50264364cce5dd; DLDWS-001 IN_PROGRESS shared by downloader and discovery-writer-safety, contracts 1.0.0 and common 1.0.1. Historical candidate image/source results are comparison evidence only; no byte-identical image reproduction claim is required.

ACCEPTANCE: exact Dockerfile-only diff; both smoke calls preserved with only the second moved after final overlay SHA/compile; existing Python 3.10 build stages PASS; final UI smoke confirmed in build log after overlay; all 10 overlay hashes PASS; Writer and Stage source/entrypoint boundaries unchanged; governance/diff/latest-remote checks PASS. Otherwise stop without product promotion. PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

NEXT_DECISION: If all gates pass, promote this Dockerfile-only change and result records. Operational rollout and broader source consolidation remain separate work.

## DLDWS-001 FINAL UI SMOKE PLACEMENT — EXECUTION RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; DOCKERFILE_SCOPE=PASS; UI_SMOKE_PLACEMENT=PASS; ISOLATED_PY310_BUILD=FAIL_BEFORE_BUILD_STEPS; FINAL_UI_SMOKE=NOT_RUN; OVERLAY_10_HASHES=NOT_RUN_IN_IMAGE; WRITER_STAGE_BOUNDARY=INCOMPLETE; GIT_PROMOTION=NOT_RUN; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

The isolated Dockerfile diff is exactly one moved RUN: the initial UI smoke remains at line 64; the second is now at line 175 immediately after final overlay SHA/compile. Exact expected move comparison passed, overlay source manifest was unchanged, expected prior final-image sources matched 319/319 statically, git diff --check passed and no source/test/Stage file changed. New candidate Dockerfile SHA-256: 4bc8ad8c51ef6bea92954c87910bbba8a98a8c052b5be4b3bab54879c53dc5f3.

The single authorized build command stopped before any Dockerfile step: BuildKit returned the error: network mode bridge not supported by buildkit. The existing builder reports worker network=host; host networking could reach operating services, so no fallback build or builder reconfiguration was attempted. Candidate tag dldws001-ui-smoke-postoverlay:20261028-bfc9ebf was absent and no image ID was created. Production Downloader and other running containers retained their preflight IDs, images and running state. No container was started, stopped or attached to a network/volume. Full error and preflight outputs remain in the isolated candidate evidence path /tmp/dldws001-ui-overlay-20261028/evidence/build.log.

No Dockerfile or product code is promoted. The one-line candidate remains only in isolated worktree /tmp/dldws001-ui-overlay-20261028. To resume requires a separate decision about using a dedicated BuildKit builder with a build-only bridge network; then a fresh preflight and one build attempt. Do not treat the image as built or the final UI smoke/overlay image checks as passed.

## CURRENT USER APPROVAL — DLDWS-001 DEDICATED BUILDKIT UI SMOKE RETRY (2026-10-28 KST)

### OBJECTIVE

Reuse the exact preserved Dockerfile candidate and perform one isolated Python 3.10 image build using a dedicated `docker-container` BuildKit builder only after network isolation is demonstrated. If every requested build and final UI/source check passes, promote the approved one-line Dockerfile move and paired result documentation by normal fast-forward. This approval authorizes no new Dockerfile change, product behavior change, host firewall/routing change, production operation, or deployment. It keeps DLDWS-001 IN_PROGRESS in Downloader and Discovery Writer Safety (contracts 1.0.0; common contract 1.0.1); other workstream routes remain unchanged.

### APPROVED_SCOPE

- Register this same approval in both paired ACTIVE_WORK files and canonical CURRENT_HANDOFF; verify governance and `git diff --check`, fast-forward from the exact remote base, and remote readback before builder/network work. Approval base and last confirmed remote HEAD: `ca4008dd5016e331db3eb909eb6fea301b75ad20`.
- Read-only verify the preserved candidate `/tmp/dldws001-ui-overlay-20261028/`, exact Dockerfile SHA-256 `4bc8ad8c51ef6bea92954c87910bbba8a98a8c052b5be4b3bab54879c53dc5f3`, and the previous BuildKit error log. The only candidate product change is the approved move of the second `teddy_library_ui_smoke.py` invocation to immediately after final runtime overlay SHA/compile; retain the first invocation and all other commands. Do not alter the original candidate, logs, source or existing images.
- First record existing Docker/buildx versions, context, default builder/worker network, networks and attached running containers, image/tag state, and memory/storage. Do not change or select the default builder.
- Prepare a uniquely named dedicated Docker `bridge` build network and `docker-container` builder. Use a supported `--driver-opt network=<dedicated-build-network>` for the BuildKit daemon and a supported `--oci-worker-net=bridge` worker setting; run only with this builder selected explicitly and use the worker's isolated `default` network for Dockerfile RUN. Never use host networking, `network.host`, `security.insecure`, or any production Docker network.
- Before building, prove by existing read-only network policy and bounded harmless checks that the BuildKit daemon and RUN workers cannot reach host/operational services, private/internal routes, Docker host gateway, or IPv6 bypasses, while required public dependency access is available. Separate daemon and worker network evidence. If bridge isolation alone is the only evidence, or a host firewall/routing/shared network-policy change is required, stop with NETWORK_ISOLATION=BLOCKED; do not build.
- Once all isolation gates pass, reuse the candidate in a fresh isolated build context and make exactly one build attempt with a unique temporary tag. Keep existing build checks and final UI smoke; capture full logs, resolved build inputs, image ID, overlay 10-file hashes, smoke execution after overlay, Writer/Stage9/11/12 boundaries, and unchanged production container state. Do not push an image or connect operational volumes, sockets, databases, NAS, Jellyfin, or networks.
- Only if all mandatory gates pass, promote the Dockerfile-only product diff and these paired ACTIVE_WORK/CURRENT_HANDOFF result records by a normal fast-forward; then read back branch SHA, Dockerfile diff/hash and changed-file list. Otherwise promote result documentation only and retain the candidate.

### PROHIBITED_SCOPE

No default-builder modification; no host firewall, routing, or shared network-policy change; no host networking or BuildKit privilege entitlement; no operational service/container/network/volume/socket/data access; no Dockerfile or other product-source/test/overlay/patch change beyond the exact preserved candidate; no image retag/overwrite/push or repeated build; no contract/router/task-ID/other-workstream change; no Stage9/11/12 change; no production restart/deploy; no broad refactor.

### ACCEPTANCE_CRITERIA

The preserved candidate hash and exact one-line move match; governance/diff/readback passes; dedicated builder and worker network settings are supported and verified; internal operational reachability and host/IPv6 bypass are demonstrably blocked without changing shared policy; one isolated Python 3.10 build completes; existing build checks pass; the final overlay hashes and post-overlay UI smoke execute and pass; Writer/Stage boundaries, entrypoint, production containers and operational state remain unchanged. Any FAIL/UNKNOWN stops build or promotion at the relevant gate. `PRODUCTION_CHANGED=NO`; `DEPLOY=NOT_RUN`.

### NEXT_DECISION

If isolation cannot be proven under existing policy, report the exact missing evidence and stop without building. If the single build fails, preserve its log and request a separate decision before any further attempt. Promote the one-line Dockerfile change only if all acceptance gates pass; operational deployment and later source consolidation remain separate approvals.

## DLDWS-001 DEDICATED BUILDKIT RETRY — NETWORK ISOLATION BLOCKED (2026-10-28 KST)

AUTHORIZATION=PASS; CANDIDATE_INTEGRITY=PASS; DEDICATED_BUILDER=BLOCKED; WORKER_BRIDGE_MODE=NOT_CONFIGURED; NETWORK_ISOLATION=BLOCKED; ISOLATED_PY310_BUILD=NOT_RUN; FINAL_UI_SMOKE=NOT_RUN; OVERLAY_10_HASHES=NOT_RUN; WRITER_STAGE_BOUNDARY=INCOMPLETE; GIT_PROMOTION=NOT_RUN; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- The additional approval was registered identically in both DLDWS-001 ACTIVE_WORK files and this handoff, passed the paired and all-workstreams governance checks plus `git diff --check`, and was fast-forwarded/read back at canonical SHA `163d9a4227a4f898c8c7ac9c1f0c29d6c7f30c82` before Docker inspection.
- The preserved candidate remains unchanged at `/tmp/dldws001-ui-overlay-20261028/`; its Dockerfile SHA-256 is `4bc8ad8c51ef6bea92954c87910bbba8a98a8c052b5be4b3bab54879c53dc5f3`. Its original failure log still records the earlier unsupported `--network=bridge` error. The reserved build tag `dldws001-ui-smoke-postoverlay:20261028-bfc9ebf` is absent.
- Read-only Docker preflight: Engine 29.7.2, Buildx 0.36.1, default builder driver `docker`, BuildKit v0.32.2, worker network `host`. The default builder was not modified. The running Downloader and other containers remain attached to `missav-dlp-web_default`; no dedicated network or builder was created.
- The existing Docker host has a private-LAN default route and IPv6 enabled on its uplink. Existing nftables input/output policy is ACCEPT; Docker bridge forwarding permits bridge egress, and `DOCKER-USER` contains only limited ingress rules for published UI ports, not a general private-destination or IPv6 egress deny. The standard bridge is non-internal with inter-container communication and masquerading enabled; the production bridge is also non-internal. Thus a new ordinary bridge cannot prove isolation from host, operational/private destinations, or IPv6 paths. An internal-only bridge would prevent the external apt/Python/SpoofDPI inputs required by this Dockerfile. Establishing public-only egress would require a new host/shared network policy, which this approval prohibits.
- The network-isolation gate therefore stopped before creating Docker resources or starting a build. This retry performed zero image builds; final UI smoke, in-image overlay hashes, and current Writer/Stage boundary checks were not run. The earlier BuildKit failure remains historical evidence and was not reclassified.
- No Dockerfile/product file was promoted and no production container, image, service, volume, network, or data was changed by this attempt.

### NEXT_DECISION

To resume, provide an already-existing, verifiable egress path that permits required public build inputs while denying host, private/operational destinations and IPv6 bypasses, or separately approve a scoped network-isolation policy change. Until then keep the approved Dockerfile candidate isolated and do not build or promote it. Production deployment and broader source consolidation remain separate approvals.

## CURRENT USER APPROVAL — DLDWS-001 EXISTING-IMAGE OFFLINE UI SMOKE AND DOCKERFILE PROMOTION (2026-10-28 KST)

### OBJECTIVE AND SUPERSESSION

For this bounded run, the user-approved existing-image offline verification replaces the earlier requirement for a new Python 3.10 image-build PASS. It does not erase or reclassify the earlier BuildKit failure and does not claim a new full Dockerfile build. Keep DLDWS-001 `IN_PROGRESS` in `downloader,discovery-writer-safety`, both domain contracts at 1.0.0 and common contract at 1.0.1; do not change the router, task ID, or other workstream state.

### APPROVED_SCOPE

- Register this same approval in both paired ACTIVE_WORK files and canonical CURRENT_HANDOFF. Pass selected-workstream and all-workstreams governance checks plus `git diff --check`, normal fast-forward from the verified canonical head, and remote readback before image inspection/test execution.
- Read-only verify existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31` (`dldws001-activation-final:20261028-qkoxk08c`), protected candidate `/tmp/dldws001-ui-overlay-20261028/`, candidate Dockerfile SHA-256 `4bc8ad8c51ef6bea92954c87910bbba8a98a8c052b5be4b3bab54879c53dc5f3`, prior promotion evidence and the previous network-isolation block. Any mismatch stops the run.
- Compare the candidate to the latest canonical Dockerfile. Permit only the exact move of the second `RUN python teddy_library_ui_smoke.py` to immediately after final runtime overlay SHA-256 and compile verification. Keep the first invocation and all other Dockerfile commands and relative ordering unchanged. Do not edit the candidate, tests, manifest, overlays, patches, or product source.
- After registration readback, run a disposable container from that exact existing image only: `--network none`, read-only root, no mounts/secrets/ports, drop all Linux capabilities, `no-new-privileges`, bounded CPU/memory/PIDs/time, Python bytecode disabled, and only a minimal temporary filesystem if required; remove it automatically. Verify Python 3.10, UI smoke/assets, all ten overlay hashes against the image manifest, and execute `python -B teddy_library_ui_smoke.py` from the image's actual `/app`. Capture actual PASS output and exit status. Do not rerun unrelated prior PASS tests.
- Verify prior Writer and Stage9/11/12 boundary evidence and current source/operational-container invariance read-only; do not claim new boundary tests or a new full build. A successful offline smoke proves the existing image's UI source and candidate command placement only.
- If and only if all requested conditions pass, promote the single Dockerfile change and these paired result documents via normal fast-forward and remote file/hash readback. On any FAIL/UNKNOWN, promote documentation only. `NEW_IMAGE_BUILD=NOT_RUN`; production deployment remains unauthorized and `DEPLOY=NOT_RUN`.

### PROHIBITED_SCOPE

No Docker image build or BuildKit/builder/network/firewall change; no operational container/service restart, deployment, network/volume/socket/database/NAS/Jellyfin access or write; no product change except the exact Dockerfile candidate if all gates pass; no UI/test/assertion/manifest/overlay/patch edit; no repeated unrelated tests; no Stage9/11/12 source/service/timer change; no dirty/protected worktree or evidence modification; no contract/router/task-ID/other-workstream change; no broader refactor.

### ACCEPTANCE_CRITERIA

Canonical preflight and approval readback pass; existing image ID and candidate Dockerfile SHA match; exact one-line move and two-call placement pass static comparison; the isolated offline container meets all restrictions; Python 3.10, manifest 10/10 hashes and actual UI smoke pass; previous Writer/Stage boundary evidence remains valid and current operational containers are unchanged. If any condition fails or is unknown, do not promote Dockerfile. Record that no new image was built and distinguish the existing-image verification from historical build evidence.

### NEXT_DECISION

Promote only the one-line Dockerfile move after all acceptance checks pass. If offline image validation fails or any identity differs, preserve candidate/evidence and stop; further changes or a new build require separate approval. Any operating deployment and broader source consolidation remain separate work.

## DLDWS-001 EXISTING-IMAGE OFFLINE UI SMOKE — RESULT AND DOCKERFILE PROMOTION (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; DOCKERFILE_SCOPE=PASS; EXISTING_IMAGE_ID=PASS; OFFLINE_TEST_ISOLATION=PASS; FINAL_UI_SMOKE=PASS; OVERLAY_10_HASHES=PASS; WRITER_STAGE_BOUNDARY=PASS_HISTORICAL_EVIDENCE_REUSED; NEW_IMAGE_BUILD=NOT_RUN; GIT_PROMOTION=PASS; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- The new validation-basis approval was registered/read back at `95d06596bdca27f21cd8434ba4d132759472c494`. Existing prior BuildKit network failure and isolation block remain in history and retain their original FAIL/BLOCKED states.
- Existing image identity passed: `dldws001-activation-final:20261028-qkoxk08c`, `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`. No image was built. Prior Writer, source-hash, Downloader and Stage boundary evidence belongs to that unchanged image and is reused as historical evidence only; unrelated prior tests were not repeated.
- Protected candidate `/tmp/dldws001-ui-overlay-20261028/Dockerfile` SHA-256 is `4bc8ad8c51ef6bea92954c87910bbba8a98a8c052b5be4b3bab54879c53dc5f3`. Static comparison against the canonical Dockerfile passed: exactly two UI smoke invocations remain; the first stays at line 64, and only the second moves from line 153 to line 175, immediately after final overlay SHA-256 and compile. All other Dockerfile lines/order and all product source, patch, overlay, test and Stage files are unchanged. `git diff --check` passed.
- Existing-image test ran with `docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --pids-limit 32 --memory 256m --memory-swap 256m --cpus 0.5 --user 65534:65534 --env PYTHONDONTWRITEBYTECODE=1 --entrypoint /bin/sh <image-id> -ceu ...`; no mounts, injected service settings/secrets, ports or extra network were used. Container Python was 3.10.22. It verified the UI smoke and required HTML/JS/CSS files, then `sha256sum -c dldws001-source-sha256.txt` returned 10/10 OK:
  - `app.py` `f2ffdc1542f1203e7c533bf0116d617bb9f7d2a9d9fb937455b75f17d640244e`
  - `teddy_bootstrap.py` `b96850dbfaa585f5cf2abb3fdbe328030706fc159aba8875656fe2c775e433f3`
  - `teddy_download_safety.py` `52e1801aa35745891ea8c6946efde20c9752598bdfeedf20c5f13a7581966d03`
  - `teddy_downloader_admin.py` `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`
  - `teddy_entrypoint.py` `c36799eace49e3f6df7fbdce69524c6f9f5d31a8b4588d1d65f14993b44c1357`
  - `teddy_generic.py` `f19362ebeecf6d517c7acbe97629c2c34f97017957c0a324d090fc45b6abf339`
  - `teddy_mp4_queue.py` `bd2f29b1df32cef4e60d2eb2b93637157d0f3e0fd38a706f4ef0312a835a3d53`
  - `teddy_routing.py` `275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231`
  - `teddy_storage.py` `d678abce28a0545d7e9d47633f79cff729c18d7e9436b82c2c31c2921fe914f9`
  - `templates/index.html` `4d379e37c76e25781ea4eda8d169af5f24d70a4d53ef74808dc088c37b85766f`
- Actual command in the image: `python -B teddy_library_ui_smoke.py`; exit code 0, output `Stage13 UI-P1 Library UI shell smoke: OK`. The disposable container was auto-removed. The running-container ID/image/status/network snapshot was unchanged before and after.
- The one-file Dockerfile promotion commit `854618a2239bffd9087349ddb55050d44d5fc95a` was a normal fast-forward from `95d06596bdca27f21cd8434ba4d132759472c494`. Remote readback confirmed the only product file is `Dockerfile`, with SHA-256 `4bc8ad8c51ef6bea92954c87910bbba8a98a8c052b5be4b3bab54879c53dc5f3` and the same one-line movement. Writer/Stage boundaries were not retested; previous PASS evidence remains applicable to unchanged code in the identical existing image.

### VERIFICATION LIMIT

This result establishes that the current existing image's final UI source passes the UI smoke, its ten overlay files match the manifest, and the Dockerfile command is now positioned after the final overlay checks. `NEW_IMAGE_BUILD=NOT_RUN`: a complete build from the changed Dockerfile, present-day dependency resolution, and byte-identical image reproduction were not verified. The previous BuildKit failure remains historical and unresolved as a build-environment issue. No operating deployment or broader source consolidation is authorized by this result.

## CURRENT USER APPROVAL — DLDWS-001 ADMIN SMOKE / FINAL OVERLAY INTERFACE ALIGNMENT (2026-10-28 KST)

### OBJECTIVE

Minimally correct the existing `teddy_downloader_admin_smoke.py` so it independently validates the root build-stage administrator and the final runtime-overlay administrator using each module's actual interface. Do not change either administrator implementation or consolidate/remove duplicate modules. Keep DLDWS-001 `IN_PROGRESS` in the paired `downloader,discovery-writer-safety` workstreams (contracts 1.0.0; common 1.0.1); leave router, task ID, other workstreams and Stage9/11/12 ownership unchanged.

### APPROVED_SCOPE

- Register this identical task approval in both paired ACTIVE_WORK files and canonical CURRENT_HANDOFF; run the shared governance and diff checks, normal fast-forward, and remote readback before editing the smoke.
- Read-only inspect `teddy_downloader_admin_smoke.py`, root and overlay admin modules, overlay `teddy_entrypoint.py`, `teddy_download_safety.py`, `teddy_mp4_queue.py`, `teddy_bootstrap.py`, and Dockerfile order. Confirm the safe-retry callback registration and `install()` path before choosing test dispatch.
- Modify only `teddy_downloader_admin_smoke.py`. Preserve root `manual_retry()` test behavior/assertions for the pre-overlay build stage. For final overlay tests, explicitly select/identify the overlay module by import path and SHA; do not call its absent `manual_retry()`. Model only the actual `core._teddy_safe_retry_task` callback boundary, and do not claim a mocked callback proves the implementation itself.
- Adapt fixtures to the actual final contract, including shared-lock identity `safety_module._TASK_STATE_LOCK is core.queue_admission_lock` and MP4 `_job_path`/`has_task` file/state consistency. Preserve existing assertions and add only the minimum checks for safe lock/MP4 refusals, allowed callback use, truthful partial-result accounting and failed-save/admission behavior.
- Preserve checks for failed-only retry selection; completed/paused/queued/MP4 duplicates; disk/inode exhaustion; partial success/failure accounting; retry state/count; fragment hashes; SpoofDPI secret redaction; and UI safety text. Do not bypass product guards or duplicate production retry code in the smoke.
- Test root and overlay interfaces separately in the existing Python 3.10.22 image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`, using read-only test-source mounts only as needed. Use `--network none`, read-only container root, no operational volume/secret/port/socket/database/NAS, dropped capabilities, `no-new-privileges`, bounded CPU/memory/PIDs/time and automatic container removal. Report imported administrator path/hash and test counts for each run. No image build or unrelated regression suite repetition.
- If every required root/overlay assertion passes, promote only `teddy_downloader_admin_smoke.py` plus these paired result documents by normal fast-forward; verify remote HEAD and file hashes. If a product defect or FAIL/UNKNOWN occurs, do not promote the smoke; record only evidence and the next decision.

### PROHIBITED_SCOPE

No administrator or other product-source edit; no overlay/manifest/Dockerfile/build-script change; no assertion weakening or safety bypass; no duplicate-module consolidation/removal; no Docker build/deploy/restart or builder/network/firewall change; no operational download/queue/DB/NAS/media/Writer/Stage9/11/12 action; no protected worktree/evidence overwrite; no contract/router/task-ID change; no unrelated or repeated test suite.

### ACCEPTANCE_CRITERIA

Preflight and paired approval readback pass; exact change scope is the smoke file; root implementation's existing `manual_retry()` behavior remains verified; final overlay administrator is imported by its actual path/hash and tests only its supported callback/locking/MP4 interface; existing and new safety assertions pass without weakening; root and overlay test counts/results are separately recorded; overlay product hashes and operating state remain unchanged; governance/diff/normal fast-forward/readback pass. `PRODUCT_SOURCE_CHANGED=NO`; `NEW_IMAGE_BUILD=NOT_RUN`; `PRODUCTION_CHANGED=NO`; `DEPLOY=NOT_RUN`.

### NEXT_DECISION

Promote the test-only correction if all acceptance checks pass. Stop and preserve the exact cause on any product failure or unknown. Administrator module consolidation remains a separate approved task.

## DLDWS-001 ADMIN SMOKE INTERFACE ALIGNMENT — RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; SMOKE_CHANGE_SCOPE=PASS; ROOT_ADMIN_SMOKE=PASS; OVERLAY_ADMIN_SMOKE=PASS; SAFETY_ASSERTIONS_PRESERVED=PASS; SHARED_LOCK_MP4_BOUNDARY=PASS; PRODUCT_SOURCE_CHANGED=NO; NEW_IMAGE_BUILD=NOT_RUN; GIT_PROMOTION=PASS; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- The only product-test file changed is `teddy_downloader_admin_smoke.py`. Its root-mode tests retain their original function bodies and assertions. The smoke now explicitly selects an administrator module by mode, path, and SHA-256.
- Existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31` was re-identified. Root administrator `/app/teddy_downloader_admin.py` SHA-256 `f764ca8368e178f69d0343c738e7662429b44498592a36b7505b33536b7ad74d`: 4 PASS / 0 FAIL. Final overlay administrator `/app/teddy_downloader_admin.py` SHA-256 `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`: 6 PASS / 0 FAIL.
- Overlay checks cover identity-shared lock acceptance and missing/mismatched-lock refusal; actual MP4 queue job consistency and refusal on path lookup error, inconsistent presence, symlink job, and unknown stage; callback-only retry dispatch; and failed callback accounting. The callback is mocked at the supported interface, so the safe-retry implementation itself is not claimed tested here.
- The existing overlay manifest passed all 10 SHA-256 entries in the image. Both disposable runs used `--network none`, read-only root, no operational mounts/ports/secrets, dropped capabilities, no-new-privileges, bounded resources, and `--rm`. The image ID and running-container ID/image/name/network snapshot remained unchanged; no test container remained.
- `git diff --check` and paired/all-workstream governance validation passed. Promotion contains the smoke and these three DLDWS-001 records only, on a normal fast-forward. The runtime overlay, administrator product modules, Dockerfile, Stage9/11/12 sources, and production services were not changed. No image was built or deployed.

### NEXT_DECISION

Keep DLDWS-001 and the existing duplicate administrator modules unchanged. Any later module consolidation or operational retry-path testing requires its own approved scope.

## CURRENT USER APPROVAL — DLDWS-001 SINGLE ADMINISTRATOR SOURCE CANDIDATE (2026-10-28 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user approves a minimal isolated candidate that makes root `teddy_downloader_admin.py` the single product source, using the exact verified final administrator bytes (SHA-256 `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`). Inspect patch/call/build dependencies first; remove only its duplicate runtime-overlay product file if the root COPY supplies identical final bytes. Align the administrator smoke and its Dockerfile placement with the supported final callback/shared-lock/MP4 interface; preserve existing final UI smoke, all patch effects and the unchanged ten-entry overlay manifest. Allowed candidate changes are those two administrator paths, `teddy_downloader_admin_smoke.py`, and `Dockerfile`. Record a safety-coverage mapping for retired legacy tests, preserving authentication/CSRF, capacity/inode, selection/duplicates, result accounting, MP4 safety and fragment protections. Keep mocked callback coverage distinct from actual safe-retry implementation evidence.

Register this identical approval in both DLDWS-001 ACTIVE_WORK files and canonical handoff; pass governance/diff and normal fast-forward/readback before creating a new isolated product-candidate worktree. Reuse the exact existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31` only as an offline read-only baseline. Use network-none/read-only disposable bounded containers with synthetic fixtures and read-only candidate mounts, no operational resources. Verify source-byte identity, single product copy, static build order, offline final placement and manifest 10/10, supported administrator smoke, safety mapping, protected source and production invariance. Preserve earlier root 4/4 and overlay 6/6 results as history.

### PROHIBITED_SCOPE

No retry/product-policy redesign, actual safe-retry/lock/concurrency change, manifest weakening, other patch/overlay/module consolidation, Stage9/11/12 or Writer source/service changes, operating Docker/network/BuildKit/firewall/data/NAS/DB/Jellyfin/media actions, deployment, protected worktree/evidence changes, or contract/router/task-ID changes. No new image build without an approved safe environment. The earlier one-line UI-change build waiver does not apply to this product integration.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Prepare and preserve an isolated, verified candidate and evidence without product promotion. Keep DLDWS-001 IN_PROGRESS in downloader,discovery-writer-safety, both contracts 1.0.0 and common contract 1.0.1. Stop with DESIGN_BLOCKED if additional product paths or safety-behavior changes are needed. Report NEW_IMAGE_BUILD=NOT_RUN when no full build is verified, and PRODUCT_GIT_PROMOTION=NOT_RUN. After offline validation, present remaining build risk and obtain a separate promotion decision; only approval/result documentation is currently authorized for canonical fast-forward/readback. Production deployment remains separate.

## DLDWS-001 SINGLE ADMINISTRATOR SOURCE — ISOLATED CANDIDATE RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; SINGLE_SOURCE_DESIGN=PASS; ADMIN_SOURCE_IDENTITY=PASS; DUPLICATE_REMOVAL=PASS (candidate only); BUILD_CHAIN_COMPATIBILITY=INCOMPLETE (static checks PASS, full build unverified); ADMIN_SMOKE=PASS (8/8, 0 FAIL); SAFETY_COVERAGE=PASS (administrator boundary only); FINAL_MANIFEST_10=PASS; STAGE_WRITER_BOUNDARY=PASS (source invariance); NEW_IMAGE_BUILD=NOT_RUN; PRODUCT_CANDIDATE=READY; PRODUCT_GIT_PROMOTION=NOT_RUN; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- Approval was registered and read back at canonical `5f0364836d4e29a2c6fdb4433e72ee76dc3c355f` before product work. Candidate worktree: `/tmp/dldws001-admin-single-candidate-20261028`. Only four candidate paths differ: root administrator, removal of its duplicate overlay administrator, administrator smoke, and Dockerfile. This result update promotes documentation only; canonical product files remain unchanged.
- Previous root administrator SHA-256: `f764ca8368e178f69d0343c738e7662429b44498592a36b7505b33536b7ad74d`. Candidate root is byte-identical to verified final administrator `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`. Candidate product copies decrease from two to one; removed path is `downloader_runtime_overlay/teddy_downloader_admin.py`. The unchanged ten-entry manifest verifies the root-supplied file after overlay COPY. Offline ten-path COPY placement and existing-image manifest both pass 10/10.
- Administrator patch changes bootstrap import/install only. Existing patch order, compile checks, final UI smoke, final hash checks and CMD remain unchanged. Only administrator smoke moves from line 116 to post-overlay line 175. Runtime safety/MP4 modules are then available. Candidate Dockerfile SHA-256: `f65182ad2417aaa37795b4d090ee72930d79118fb296c522e5aa9cbeb11aceff`; smoke SHA-256: `f8c6f67b897775e6a936683d5411608ae69f0a2e928923644fcbd64d2ec58af0`.
- New evidence: one bounded disposable test container from existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`, Python 3.10.22, network none/read-only root, only two read-only source mounts, no operational resources. Compile and 8 administrator tests PASS, exit 0; all previous final-interface assertions are retained and SpoofDPI/UI test bodies are unchanged. New final-interface checks replace root capacity/inode and mixed-result checks; actual unchanged `teddy_auth` verifies unauthenticated 401, missing/wrong CSRF 403 and valid token 200. Fragment hashes, task records, duplicate/MP4 guards, shared lock and failed callback accounting remain covered. Callback behavior is mocked: actual safe-retry state reset/persistence/admission is not newly tested. The unchanged final entrypoint still owns that behavior. Historical root 4/4 and overlay 6/6 remain historical results.
- Read-only dependency inspection also found legacy `manual_retry` references in root `teddy_entrypoint.py:331` (intermediate source replaced by final overlay before runtime) and standalone `teddy_downloader_admin_flask_smoke.py:95` (legacy fixture absent from Dockerfile/CI, already incompatible with final lock/MP4 interfaces). They are preserved, not executed or represented as current supported tests. Raw pre-overlay entrypoint/legacy-fixture execution remains a limitation; aligning them requires additional scope. Final runtime entrypoint has no such call.
- Persistent root-only evidence and exact candidate files: `/opt/missav-dlp-web/source-evidence/dldws001-admin-single-20261028-f3ae6e8/`; evidence manifest SHA-256 `f0d369d902d274ed87d748d0bb2a01b8b2b09e076da050d9ec0dab112c1d375a`, 38/38 entries verified. `REVIEW.md` contains the safety mapping and build dependency analysis; `candidate.patch`, baseline files, candidate hashes and actual test logs are preserved. Existing image, production ID/image/status/start time, running containers and Docker networks compare unchanged; disposable container removed. Writer/Stage9/11/12 sources and routes are unchanged.

### NEXT_DECISION — PRODUCT PROMOTION HELD

No new Dockerfile image build was attempted because an approved isolated build environment is unavailable. Static ordering, ten-file placement and existing-image smoke do not establish a full build or current dependency reproduction. Obtain a separate user choice before product promotion: accept this bounded byte-identity/offline evidence as the promotion criterion, or first complete a full build in a separately approved safe environment. Do not automatically reuse the prior UI-only build waiver. Keep DLDWS-001 IN_PROGRESS and all routing unchanged; operational deployment remains separate.

## CURRENT USER APPROVAL — DLDWS-001 SINGLE ADMINISTRATOR CANDIDATE PROMOTION (2026-10-28 KST)

### OBJECTIVE AND SCOPE

The user explicitly accepts the preserved offline verification evidence as the promotion criterion for the existing administrator single-source candidate. Promote exactly the candidate's four product paths (`teddy_downloader_admin.py`; deletion of `downloader_runtime_overlay/teddy_downloader_admin.py`; `teddy_downloader_admin_smoke.py`; `Dockerfile`) and update the two paired DLDWS-001 ACTIVE_WORK records plus this canonical handoff. Use a new clean worktree from the current canonical head, recheck candidate/evidence hashes and exact diff, pass governance/diff checks, then use only normal fast-forward and remote readback. The user does not authorize a full Docker image build or production deployment.

### REQUIRED PRESERVATION AND VERIFICATION

Preserve administrator SHA-256 `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`, the ten-entry runtime manifest unchanged, every other overlay file, all other Dockerfile patch/verification order, final UI smoke, Writer activation boundary, Stage9/11/12 files and final CMD. Reuse the exact candidate with recorded historical 8/8 admin smoke; do not rerun it. Verify the root administrator bytes, duplicate deletion, final source manifest values, smoke-after-overlay placement, original candidate diff scope, evidence manifest, and source/production invariance before promotion. Keep the known legacy `manual_retry()` references in root `teddy_entrypoint.py` and `teddy_downloader_admin_flask_smoke.py` unchanged and report their pre-overlay/legacy execution limitation.

### FIXED VALIDATION LIMITS

Keep `BUILD_CHAIN_COMPATIBILITY=INCOMPLETE` and `NEW_IMAGE_BUILD=NOT_RUN`; do not alter the earlier BuildKit network-isolation record. Do not imply that full Dockerfile rebuild, current dependency resolution, legacy pre-overlay runtime compatibility, or deployment passed. Result records must distinguish product source promotion from `DEPLOY=NOT_RUN`.

### PROHIBITED_SCOPE

No changes outside the four product paths and three result documents; no new or substituted product implementation; no manifest or other overlay change; no patch reordering; no Writer/Stage9/11/12, contract, router or task-ID change; no BuildKit/network/firewall change, image build, operational container/service/data/media/queue/DB/NAS/Jellyfin action, or deployment; no force push or merge on conflict; no protected dirty worktree or prior evidence modification.

### ACCEPTANCE_CRITERIA

Candidate and 38-entry evidence manifest match their approved hashes; product diff is exactly four paths; `ADMIN_RUNTIME_SHA=PASS`; `FINAL_MANIFEST_10=PASS`; historical smoke result is labeled `HISTORICAL_PASS`; governance and `git diff --check` pass; latest remote head is the parent of the promotion commit; remote readback confirms all seven approved files and exact hashes, including the overlay file deletion. Keep DLDWS-001 `IN_PROGRESS` for `downloader,discovery-writer-safety`, domain contracts 1.0.0 and common contract 1.0.1. `BUILD_CHAIN_COMPATIBILITY=INCOMPLETE`; `NEW_IMAGE_BUILD=NOT_RUN`; `PRODUCTION_CHANGED=NO`; `DEPLOY=NOT_RUN`.

## DLDWS-001 SINGLE ADMINISTRATOR SOURCE — PRODUCT PROMOTION RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; CANDIDATE_INTEGRITY=PASS; PRODUCT_DIFF_SCOPE=PASS; ADMIN_SINGLE_SOURCE=PASS; ADMIN_RUNTIME_SHA=PASS; ADMIN_SMOKE=HISTORICAL_PASS (8/8); FINAL_MANIFEST_10=PASS; BUILD_CHAIN_COMPATIBILITY=INCOMPLETE; NEW_IMAGE_BUILD=NOT_RUN; PRODUCT_GIT_PROMOTION=PASS; REMOTE_READBACK=PASS; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- The user-approved promotion decision supersedes the preceding candidate-only `NEXT_DECISION`. Promotion commit `628c9c5484341d36f7b79c2b332f598ae476a44e` is a normal fast-forward from authorization commit `f2c12c490d9816655215ce37a907ff6fce7e5d75`; remote branch readback confirmed the same promotion SHA and exact four-path diff.
- Remote product changes: `M Dockerfile`, `D downloader_runtime_overlay/teddy_downloader_admin.py`, `M teddy_downloader_admin.py`, `M teddy_downloader_admin_smoke.py`. Root administrator SHA-256 is `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`, identical to the previously verified final implementation. The duplicate overlay module is absent. Smoke SHA-256 is `f8c6f67b897775e6a936683d5411608ae69f0a2e928923644fcbd64d2ec58af0`; Dockerfile SHA-256 is `f65182ad2417aaa37795b4d090ee72930d79118fb296c522e5aa9cbeb11aceff`.
- The unchanged ten-entry overlay manifest was read back with SHA-256 `396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985`. Static final-layout and Dockerfile ordering checks pass; the administrator smoke is after final overlay copy/hash/compile and the existing UI smoke remains before it. Patch order, other overlay paths, smoke implementation, Writer activation boundary, Stage9/11/12 files and CMD were not changed.
- The same candidate's previously executed Python 3.10.22 administrator smoke result is cited as `HISTORICAL_PASS` (8/8); it was not rerun. `git diff --check`, paired governance validation and all-workstream structural validation passed. No full Dockerfile build occurred. Preserve `BUILD_CHAIN_COMPATIBILITY=INCOMPLETE` and the historical BuildKit network-isolation block.
- The known `manual_retry()` references in root `teddy_entrypoint.py` and standalone `teddy_downloader_admin_flask_smoke.py` remain unchanged. Pre-overlay entrypoint/legacy fixture execution compatibility remains unverified. No operational container, service, network, database, queue, NAS, Jellyfin, media, Writer or Stage9/11/12 state was changed; deployment remains NOT_RUN.

DLDWS-001 remains `IN_PROGRESS` in Downloader and Discovery Writer Safety with both contracts at 1.0.0; common contract remains 1.0.1. Governance, Stage9/11/12 routing and task IDs are unchanged.

## CURRENT USER APPROVAL — DLDWS-001 LEGACY `manual_retry()` REFERENCE CLEANUP (2026-10-28 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user authorizes removing the two remaining source references to the retired `teddy_downloader_admin.manual_retry()` interface: the obsolete intermediate `safe_retry_task()` wrapper/registration and unused admin import in root `teddy_entrypoint.py`, and the old callback call in `teddy_downloader_admin_flask_smoke.py`. A repository-wide source search found exactly these two executable Python call sites; historical governance/handoff mentions are records, not executable references. Do not change retry policy or copy the final retry implementation into the intermediate entrypoint. Keep the existing individual retry route in `app.py` and all unrelated entrypoint behavior unchanged. In the legacy Flask smoke, use an explicitly synthetic `_teddy_safe_retry_task` callback, the exact shared lock object from `teddy_download_safety`, and the final MP4 queue file/state contract; do not claim the mock validates production retry implementation.

Register this approval in both paired DLDWS-001 ACTIVE_WORK files and canonical handoff; pass governance validation, `git diff --check`, normal fast-forward and remote readback before product edits. Use a new isolated worktree from the latest canonical HEAD. Preserve the final runtime overlay entrypoint, administrator module, manifest, Writer, Stage9/11/12 sources, contracts, routing and task ID. If the intermediate bulk-retry callback is absent, it must fail closed (503); do not reconnect the legacy `app.py` retry route as a safe callback.

### VALIDATION AND PROMOTION CONDITIONS

Confirm no unexpected executable `manual_retry()` call sites exist. Run Python 3.10 syntax checks on the two changed files and the existing Flask integration smoke against the exact existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31` in a disposable `--network none`, read-only, bounded container with synthetic fixtures and no operational mounts, services, data, or secrets. Preserve authentication/CSRF, failed-only selection, completed/paused protection, duplicate download/MP4 guards, storage/inode refusal, partial-result accounting, lock conflict, fragment-hash invariance, and synthetic state/queue checks. Verify zero retired calls in both files, final administrator SHA `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`, and unchanged final overlay entrypoint and manifest. If any test fails or a design conflict appears, do not promote product files; record only the result and exact limitation.

If all checks pass, promote only `teddy_entrypoint.py`, `teddy_downloader_admin_flask_smoke.py`, and these three DLDWS-001 result documents by normal fast-forward, then read back remote SHA, changed paths and file hashes. Full Docker build is not part of this task: keep `BUILD_CHAIN_COMPATIBILITY=INCOMPLETE` and `NEW_IMAGE_BUILD=NOT_RUN`. `PRODUCTION_CHANGED=NO`; `DEPLOY=NOT_RUN`.

### PROHIBITED_SCOPE

No change to final runtime overlay, administrator product module, retry policy/callback implementation, lock/storage/MP4 protections, Dockerfile, build scripts, manifest, Writer implementation or service, Stage9/11/12 code or service, contracts, router or task ID. No test assertion weakening, production container/service/data/queue/DB/NAS/Jellyfin/media operation, Docker image build, deployment, protected worktree/evidence changes, or unrelated cleanup.

## DLDWS-001 LEGACY `manual_retry()` REFERENCE CLEANUP — RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; LEGACY_REFERENCE_REMOVAL=PASS; ROOT_ENTRYPOINT_SCOPE=PASS (Python 3.10 syntax and scoped diff; runtime entrypoint not executed); LEGACY_FLASK_SMOKE=PASS (5 scenarios, 0 FAIL); AUTH_CSRF_BOUNDARY=PASS; LOCK_MP4_STORAGE_BOUNDARY=PASS; FINAL_RUNTIME_UNCHANGED=PASS; BUILD_CHAIN_COMPATIBILITY=INCOMPLETE; NEW_IMAGE_BUILD=NOT_RUN; PRODUCT_GIT_PROMOTION=PASS; REMOTE_READBACK=PASS; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- Before editing, tracked Python source had exactly two executable `manual_retry()` calls: root `teddy_entrypoint.py` and `teddy_downloader_admin_flask_smoke.py`. After editing, the repository-wide Python source search returned no call sites. The intermediate entrypoint no longer imports the administrator or replaces/registers a retry wrapper; `app.py` and its individual retry route are unchanged. If no safe callback is registered, the final administrator bulk endpoint returns 503 without changing the synthetic task or queue.
- The root entrypoint passed Python 3.10.22 syntax compilation in the isolated image; it was not imported or executed because that would initialize the full Downloader application. Product diff is limited to these two files. `teddy_entrypoint.py` SHA-256: `53842a6ec167a0b85446612479b45ae071bdf9bcd1a5287e0c39b39c926ee02f`; `teddy_downloader_admin_flask_smoke.py` SHA-256: `9062b9a0a477a0803e55e8d5b9ffa607f09c1e855ad259f632d3e7aab71a5f06`.
- The existing Flask smoke passed in a disposable Python 3.10.22 container using image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`, `--network none`, read-only root and source mount, 64 MiB temporary filesystem, dropped capabilities, `no-new-privileges`, and bounded CPU/memory/PIDs. It ran the four existing integration scenarios plus no-callback fail-closed coverage. Existing auth/CSRF, failed-only selection, completed/paused protection, queued and valid MP4-job duplicate protection, byte/inode refusal, partial failure accounting, shared-lock contention, fragment hash preservation and synthetic task/queue/save behavior passed. The test double remains synthetic and does not validate the production safe-retry callback. The first attempt stopped before assertions because the new fixture flag was not forwarded by its wrapper; only that test-wrapper wiring was corrected before the passing run.
- The smoke imported `/app/teddy_downloader_admin.py` SHA-256 `73984205a2340a05a930132bf248bb1a8c07125391167aa9d5e1c072f247cb31`, `/app/teddy_download_safety.py`, and `/app/teddy_mp4_queue.py`. The unchanged runtime overlay entrypoint SHA is `c36799eace49e3f6df7fbdce69524c6f9f5d31a8b4588d1d65f14993b44c1357`; safety SHA is `52e1801aa35745891ea8c6946efde20c9752598bdfeedf20c5f13a7581966d03`; MP4 queue SHA is `bd2f29b1df32cef4e60d2eb2b93637157d0f3e0fd38a706f4ef0312a835a3d53`; manifest SHA is `396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985`. The existing image's ten manifest entries passed `sha256sum -c`.
- `git diff --check` and paired/all-workstream governance checks passed. Product and result records were promoted by normal fast-forward and remotely read back. No full Docker build or production operation was performed. Preserve `BUILD_CHAIN_COMPATIBILITY=INCOMPLETE`, `NEW_IMAGE_BUILD=NOT_RUN`, `PRODUCTION_CHANGED=NO`, and `DEPLOY=NOT_RUN`.

## CURRENT USER APPROVAL — DLDWS-001 ROUTING SINGLE-SOURCE CANDIDATE (2026-10-28 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user authorizes an isolated candidate that keeps the verified final routing implementation byte-for-byte while removing the duplicate product copy. The only allowed product paths are `teddy_routing.py`, deletion of `downloader_runtime_overlay/teddy_routing.py`, and `teddy_patch_vpn_health.py`. Replace the root routing file with the exact current overlay source SHA-256 `275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231`. Remove only the VPN patch's insertion of `다운로드 큐에 추가했습니다.` into routing and its now-unused `ROUTING` path constant. Preserve every other VPN health, observer, import/install, reconnect, identity, recovery, and safety patch exactly. The existing `teddy_verify_build.py runtime` success-message check and the unchanged ten-entry overlay manifest must remain satisfied.

Register this exact approval in both paired DLDWS-001 ACTIVE_WORK files and this canonical handoff. Run paired and all-workstream governance validation, `git diff --check`, normal fast-forward and remote readback before candidate edits. Preserve DLDWS-001 `IN_PROGRESS`, both required workstreams and all other routing/contracts/task IDs. Build and patch reproduction must use isolated copies only. Candidate validation may reuse the existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31` read-only, with network disabled and no operational mounts or services.

### VALIDATION AND CANDIDATE CONDITIONS

Before editing, verify that root and overlay routing differ only in the known final success message and the shared-lock error wording, that the final overlay file has the specified hash, and that no other source-mutating patch targets routing. Reuse the existing Dockerfile routing smoke, relevant offline download-admission/duplicate checks and a small synthetic route check for direct/proxy/vpn/auto resolution, fallback order, domain normalization/learning, success response, invalid mode, missing lock, and save/queue calls under the admission lock. Run `teddy_patch_vpn_health.py` only on an isolated source copy and prove its remaining VPN changes still apply while candidate routing bytes remain unchanged. Verify `teddy_verify_build.py runtime`'s routing marker against the candidate file and reproduce the final overlay copy layout with all ten manifest entries matching. Keep Stage9/11/12 and Writer code/service boundaries unchanged. Do not run real networking, proxy/VPN rotation, downloads, or production data access.

Record the exact three-path diff, hashes, smoke counts, isolated patch result, ten-entry manifest result, candidate directory and remaining uncertainty in both ACTIVE_WORK files and this handoff. This approval authorizes a candidate only: keep `PRODUCT_GIT_PROMOTION=NOT_RUN`, do not build a new Docker image, and do not deploy. Documentation may be promoted by normal fast-forward/readback after candidate validation.

### PROHIBITED_SCOPE

No change to route-selection policy, fallback order, learning, queue lock/state semantics, duplicate protections, download or MP4 concurrency, `teddy_verify_build.py`, Dockerfile, manifest, other overlay or patch files, Writer implementation/service, Stage9/11/12 code/service, contracts, router or task ID. No full image build, BuildKit/network/firewall changes, operational Docker/service/data/DB/NAS/Jellyfin/media actions, production deployment, existing protected worktree/evidence changes, extra product paths, or automatic product promotion.


## DLDWS-001 ROUTING SINGLE-SOURCE CANDIDATE — RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; ROUTING_SINGLE_SOURCE=PASS (isolated candidate); ROUTING_SOURCE_IDENTITY=PASS; DUPLICATE_REMOVAL=PASS (candidate only); VPN_PATCH_COMPATIBILITY=PASS; ROUTING_SMOKE=INCOMPLETE; BUILD_CHAIN_STATIC=PASS; FINAL_MANIFEST_10=PASS; STAGE_WRITER_BOUNDARY=PASS (source/diff boundary only); NEW_IMAGE_BUILD=NOT_RUN; PRODUCT_CANDIDATE=BLOCKED; PRODUCT_GIT_PROMOTION=NOT_RUN; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- Product candidate: `/tmp/dldws001-routing-candidate-20261028`. Its exact product diff is three paths: replace root `teddy_routing.py` with SHA-256 `275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231`; delete the byte-identical overlay copy; remove only the route success-message insertion and unused `ROUTING` constant from `teddy_patch_vpn_health.py` (candidate SHA-256 `43afabdfe8fd32d24abe644913a91ade7d395ae1f2d83791d461a4a075f5947e`). Existing VPN health observer, bootstrap integration, reconnect/IP confirmation and recovery changes remain.
- Static dependency review and isolated build-chain reproduction passed: existing routing smoke and patch sequence completed; `teddy_verify_build.py runtime` accepted the success marker. The VPN health patch ran on a disposable source copy and left candidate routing bytes intact. The unchanged manifest SHA is `396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985`; a fresh recursive root-copy plus overlay-copy simulation passed all 10 entries. No Docker image was built.
- A local synthetic routing harness passed 5 groups / 0 failures under Python 3.13.5 with a minimal Flask response/context shim. It covered direct/proxy/VPN/auto selection, fallback order, canonicalization and learning, invalid-mode and missing-lock rejection, success response, and task-save/queue admission under the shared lock. It is not a Python 3.10 image test or real Flask/API integration test. The existing discovery download API/duplicate smoke was not run.
- Exact image smoke could not be run: Docker API access was denied at `/var/run/docker.sock`. The local Python 3.10.22 executable also lacks standard-library modules (`hashlib`, `ntpath`), and Flask is unavailable in the host Python. Therefore the existing image ID and image-based runtime behavior were not re-identified in this execution; do not treat earlier image evidence as a new test.
- Candidate patch, the actual Python 3.13 harness and shim, hashes, and test summary are preserved under `/tmp/dldws001-routing-evidence-20261028/`. The protected original worktree, Stage9/11/12 and Writer sources, Dockerfile, verifier, manifest, operations and services were unchanged. `git diff --check` passed.

### NEXT_DECISION

Keep the candidate unpromoted. Re-run the existing-image Python 3.10 routing and download-API smoke in an environment with Docker API access and a working Python 3.10 image. No product promotion, new image build, or deployment is authorized by this candidate result.


## CURRENT USER APPROVAL — DLDWS-001 ROUTING PYTHON 3.10 / REAL FLASK RUNTIME RECHECK (2026-10-28 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user authorizes runtime-only verification of the existing teddy_routing.py single-source candidate. Do not recreate or modify the candidate, promote product files, build an image, or deploy.

- Preserve and recheck the exact candidate at /tmp/dldws001-routing-candidate-20261028 and prior evidence at /tmp/dldws001-routing-evidence-20261028/; expected routing SHA-256 275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231, VPN patch SHA-256 43afabdfe8fd32d24abe644913a91ade7d395ae1f2d83791d461a4a075f5947e, and unchanged manifest SHA-256 396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985. Preserve a separate immutable copy of the three-path candidate diff, changed source files/hashes, previous validation records, runtime environment facts, and new logs in /opt/missav-dlp-web/source-evidence/dldws001-routing-runtime-20261028/; never overwrite an existing path or change its permissions.
- Reuse only the existing image sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31. Before execution verify Docker daemon/context/image and candidate visibility; use a disposable container with network disabled, read-only root and candidate mounts, no production resources, bounded resources, and automatic removal. Confirm Python 3.10.x, standard library, actual Flask import, candidate module path and exact SHA.
- Run the real-Flask synthetic routing checks and the existing teddy_discovery_download_api_smoke.py only after proving it uses an isolated synthetic SQLite DB and does not touch production paths, queues, workers, or networks. Keep API mock coverage distinct from direct routing admission coverage.
- Record outcomes and limits in both paired ACTIVE_WORK files and this canonical handoff. Keep task DLDWS-001, both IN_PROGRESS workstreams, contracts, router and all other workstream states unchanged.

### PROHIBITED_SCOPE

No host Python repair/package installation, Docker socket permission or group changes, privilege bypass, external Docker API, daemon/network/firewall change, image build/retag, operating container/service/data/DB/queue/NAS/Jellyfin/Writer/Stage9/11/12 action, candidate/product edit or GitHub product promotion. Do not claim any test PASS unless Codex actually ran it in the approved environment. If /opt is not writable or Docker is unavailable, preserve existing evidence untouched and report the blocker.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Candidate hashes and exact three-path diff match; persistent evidence copy matches source hashes; actual Docker image ID and Python/Flask/module provenance are confirmed; direct routing smoke and guarded Discovery API smoke pass; operating containers are unchanged; paired/all-workstream governance, diff check, normal fast-forward and remote readback pass. Only then may PRODUCT_CANDIDATE=READY; always keep PRODUCT_GIT_PROMOTION=NOT_RUN, NEW_IMAGE_BUILD=NOT_RUN, PRODUCTION_CHANGED=NO, DEPLOY=NOT_RUN. If any prerequisite is unavailable, leave the candidate unpromoted and record the exact condition and next operator action.


## DLDWS-001 ROUTING PYTHON 3.10 / REAL FLASK RECHECK — RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; CANDIDATE_INTEGRITY=PASS; EVIDENCE_PRESERVATION=PASS; DOCKER_ACCESS=BLOCKED; IMAGE_IDENTITY=NOT_RUN; PYTHON_310_FLASK=NOT_RUN; ROUTING_RUNTIME_SMOKE=INCOMPLETE; DISCOVERY_DOWNLOAD_API_SMOKE=INCOMPLETE; VPN_PATCH_COMPATIBILITY=PASS (prior isolated evidence and unchanged candidate hashes); FINAL_MANIFEST_10=PASS (prior candidate-layout evidence and unchanged manifest); BUILD_CHAIN_COMPATIBILITY=INCOMPLETE; NEW_IMAGE_BUILD=NOT_RUN; PRODUCT_CANDIDATE=BLOCKED; PRODUCT_GIT_PROMOTION=NOT_RUN; REMOTE_READBACK=PASS (approval registration); PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- Candidate integrity recheck matched the exact three-path diff and expected routing, VPN-patch and manifest SHA-256 values. No candidate or product file was changed.
- Persistent evidence was copied to /opt/missav-dlp-web/source-evidence/dldws001-routing-runtime-20261028/ with exclusive creation and SHA-256 readback. The original evidence copy manifest is 4a06182a7c4f4536b738cde58db7c6c8b2a2c0e4a4e346a3ce15eedcb5bcea76. Supplemental hashes: runtime_check.py 677e5281e07ab4b41def63881dc8eb0e44dea2f64ba9cf6342807b7b98b90773; run-on-admin-host.sh 25a1ed8b95cc7acfd5cd2a60c5dd2a083b01e15db6faae09e6862b82c6522f70; canonical teddy_discovery_download_api_smoke.py 51636dab18ad791b59c3437ed8d49abd30a7cd0b6e7d68cbc673e33a2450bf0d. Supplemental manifest SHA-256: 4123d81083bc093ab002d82a59d830d4d96ea9425d113072d8eb40c0ac35c4b1.
- Docker context inspection found only default, pointing to unix:///var/run/docker.sock. Docker client is 29.7.2; daemon access returned permission denied. No alternate authorized admin-host execution tool/context was available. Per approval, no socket permission, group, daemon, or privilege changes were attempted. Image ID, image Python/Flask, and operating-container/network snapshots therefore remain unverified.
- The host Python 3.10.22 executable cannot import standard-library modules hashlib and ntpath; host Flask is absent. No repair or package installation was attempted. No routing/API runtime tests ran.
- Static review confirmed the pinned canonical API smoke SHA matches this revision. It creates the database under TemporaryDirectory, passes that explicit path to the API, replaces enqueue_download with a test double, and checks database-byte equality. Its enqueue is mocked and is not routing admission coverage. The one-off actual-Flask runner and normal-admin-host script passed syntax checks only; they were not executed.
- Prior VPN patch-chain and candidate final-layout 10/10 results remain prior evidence, not new runtime checks. No new image build occurred. Production containers, networks and data were not intentionally accessed or changed; their before/after state could not be inspected without Docker access.

### NEXT_DECISION

Candidate remains blocked and unpromoted. On a host where the specified image exists and Docker access is already authorized, place the preserved evidence directory at the same path (or update source paths after hash verification) and run: sh /opt/missav-dlp-web/source-evidence/dldws001-routing-runtime-20261028/additional/run-on-admin-host.sh. If the Docker host is separate, transfer only the preserved candidate/test files and verify their recorded SHA-256 values first. Do not build or deploy an image.

## CURRENT USER APPROVAL — DLDWS-001 ROUTING SINGLE-SOURCE PRODUCT PROMOTION (2026-10-28 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user explicitly authorizes promotion of the already validated routing single-source candidate to the canonical product branch. This approval supersedes only the earlier hold on product promotion after the runtime recheck; prior results remain historical records. Preserve DLDWS-001 `IN_PROGRESS`, the downloader/discovery-writer-safety pair, contract versions 1.0.0, common contract 1.0.1, and all other workstream routes. Record this authorization and the actual runtime evidence in both paired ACTIVE_WORK files and CURRENT_HANDOFF before changing product files. Use a clean worktree at the latest canonical SHA and only a normal fast-forward with remote readback.

The exact approved product diff is `M teddy_routing.py`, `D downloader_runtime_overlay/teddy_routing.py`, and `M teddy_patch_vpn_health.py`. Root routing must be byte-identical to the verified final implementation (SHA-256 `275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231`). The VPN patch must be the exact candidate (SHA-256 `43afabdfe8fd32d24abe644913a91ade7d395ae1f2d83791d461a4a075f5947e`), removing only the route success-message insertion and unused `ROUTING` constant. Preserve every other VPN health observer, bootstrap, reconnect, identity, and recovery behavior. Candidate patch SHA-256: `e42509c9b33f8597ca7cc6ef49780ea598292faad56d7cd07419e193e348195a`. Preserve the overlay manifest unchanged at SHA-256 `396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985`.

### USER-SUBMITTED RUNTIME EVIDENCE

The user reports that the approved script was run on the authorized `root@downloader` server using the existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`. The preserved run log was read back: `runtime.log` reports Python 3.10.22, Flask at `/usr/local/lib/python3.10/site-packages/flask/__init__.py`, module `/candidate/teddy_routing.py` with the exact approved routing SHA, and `ROUTING_RUNTIME_REAL_FLASK_SMOKE=PASS (5 groups)`. It also reports `TEDDY_DISCOVERY_DOWNLOAD_API_OFFLINE_SMOKE=PASS` and `DISCOVERY_DOWNLOAD_DB_BYTE_UNCHANGED_SMOKE=PASS`. The saved result reports `TEST_EXIT=0` and `OPERATING_RESOURCE_SNAPSHOT=PASS`; the user separately supplied outer `EXIT_CODE=0`. Before/after container-ID, container-state, and network snapshot files have identical respective SHA-256 values. These are user/operator execution results, not tests run by Codex.

Evidence directory: `/opt/missav-dlp-web/source-evidence/dldws001-routing-runtime-20261028/runs/20261028T082156Z/`. Readback hashes: `runtime.log` `512d7d2e0480d012f386f8b142163e297e62ad8a5abf9770feea94d8341cb47c`; `result.txt` `4d0e91c3855626a8778e013bf7e164c41440a0201bfcda2f4978a0ade88d821d`; `environment.txt` `b1798233b18c18fbd6e4dc0158c85ec1af89fc2fab97725088c4c06383b2396c`. The preserved user-run log and exact source identity close the previously unrun runtime evidence gap without repeating the test.

### PROHIBITED_SCOPE

No new feature or routing/VPN/proxy policy change; no Docker image build, retag, or deployment; no operational container stop/start/recreate; no Docker daemon, socket, network, or firewall change; no task, queue, DB, NAS, Jellyfin, media, Writer socket, or service mutation; no changes to other downloader modules, Dockerfile, verifier, manifest, or Stage9/11/12 sources; no force push, automatic merge, or modification of prior candidates/evidence/protected worktrees. Any additional product path or design change blocks promotion.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Recheck the candidate's exact 3-path diff and routing/VPN/manifest hashes. Confirm the current canonical base differs from the candidate base only by the already registered documentation commits, so the product patch applies without conflict. Confirm VPN patch deletion is limited to routing-message injection and the unused path constant; Dockerfile, verifier, manifest, and other workstream sources remain unchanged. Reuse the existing candidate-layout manifest 10/10 evidence; do not present it as a new image build. Pass paired/all-workstream governance validation and `git diff --check`; create a normal fast-forward commit from the current canonical HEAD and read back the branch and exact changed paths/hashes. Keep `BUILD_CHAIN_COMPATIBILITY=INCOMPLETE`, `NEW_IMAGE_BUILD=NOT_RUN`, `PRODUCTION_CHANGED=NO`, and `DEPLOY=NOT_RUN`.

## DLDWS-001 ROUTING SINGLE-SOURCE PROMOTION — AUTHORIZATION AND RUNTIME EVIDENCE REGISTERED (2026-10-28 KST)

PROMOTION_AUTHORIZATION=PASS; USER_RUNTIME_ATTESTATION=PASS (user/operator execution); ROUTING_RUNTIME_REAL_FLASK_SMOKE=PASS (5 groups); DISCOVERY_DOWNLOAD_API_OFFLINE_SMOKE=PASS; DISCOVERY_DOWNLOAD_DB_BYTE_UNCHANGED_SMOKE=PASS; TEST_EXIT=0; OPERATING_RESOURCE_SNAPSHOT=PASS; PRODUCT_GIT_PROMOTION=PENDING; NEW_IMAGE_BUILD=NOT_RUN; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

The existing user-run evidence is at `/opt/missav-dlp-web/source-evidence/dldws001-routing-runtime-20261028/runs/20261028T082156Z/`; image ID is `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`. Runtime output identifies Python 3.10.22, actual Flask, `/candidate/teddy_routing.py`, and routing SHA `275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231`. Codex read the preserved logs and confirmed matching before/after resource snapshot hashes; the user/operator, not Codex, executed these tests. The candidate's exact patch SHA is `e42509c9b33f8597ca7cc6ef49780ea598292faad56d7cd07419e193e348195a`; VPN patch SHA is `43afabdfe8fd32d24abe644913a91ade7d395ae1f2d83791d461a4a075f5947e`; unchanged manifest SHA is `396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985`.

The prior Docker/API access block and prior candidate-only result remain historical and are superseded only as to the runtime gate and promotion hold. No image build, service change, or deployment is included.

### NEXT_DECISION

Proceed with the already approved exact three-file product promotion after the paired documentation registration is read back. Product source promotion does not authorize an image build or operational deployment.

## DLDWS-001 ROUTING SINGLE-SOURCE PRODUCT PROMOTION — RESULT (2026-10-28 KST)

CANONICAL_PREFLIGHT=PASS; USER_RUNTIME_ATTESTATION=PASS (user/operator execution); ROUTING_SOURCE_IDENTITY=PASS; VPN_PATCH_COMPATIBILITY=PASS (exact approved patch plus existing isolated patch-chain evidence); FINAL_MANIFEST_10=PASS (offline root-plus-overlay layout); PRODUCT_GIT_PROMOTION=PASS; NORMAL_FAST_FORWARD=PASS; REMOTE_READBACK=PASS; BUILD_CHAIN_COMPATIBILITY=INCOMPLETE; NEW_IMAGE_BUILD=NOT_RUN; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- Authorization and user-run evidence were registered in the paired documents and handoff in commit `5478fe4e42624c83f340488b909639d3bfed19d0`, a normal fast-forward from `c78f5c369f6dc4c7cdae0ba436884daf8fd41139`. Product promotion commit is `fc599be67ae2c790ddfb4ec637616875efce3fb8`, a normal fast-forward whose parent is the registration commit. Remote compare/readback shows exactly the three approved product paths: root routing modified, duplicate overlay routing removed, and VPN health patch modified.
- Remote root routing is identical to the verified final source: SHA-256 `275607b2249029b689e701cdddf45b960c552d8099b23a554e20a54f3f212231`, with Git blob `ccec8eee948ae249d7301166120126362faaf447` matching the previously verified overlay blob. VPN patch SHA-256 is `43afabdfe8fd32d24abe644913a91ade7d395ae1f2d83791d461a4a075f5947e`; its diff removes only the route success-message insertion and unused `ROUTING` constant. Existing VPN health observer, bootstrap, reconnect, identity, and recovery edits remain in the exact approved candidate.
- The runtime overlay routing duplicate is absent. The ten-entry manifest remains SHA-256 `396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985` and its Git blob remained `1aaa73b1e71f3afbc185cc471f0c738d234bee7f`. A disposable offline reconstruction of root source copy followed by the runtime-overlay copy passed `sha256sum -c` for all 10 entries. This is a static file-layout check, not a Docker image build.
- Remote Dockerfile blob `8a7df775c61ed8abc1f773aecd466450b879a912` and `teddy_verify_build.py` blob `c3886f5b62156339ce2640d0b7c70103f1196e41` match their pre-promotion values. No Dockerfile, verifier, Stage9/11/12 source, Writer source, contract, or router changed. `git diff --check` and paired/all-workstream governance validation passed before promotion.
- User/operator runtime log at `/opt/missav-dlp-web/source-evidence/dldws001-routing-runtime-20261028/runs/20261028T082156Z/` records existing image `sha256:00868de5586405e37f26685c5dc49133560cfe5bf6fc30a7cb848ae3e08b1c31`, Python 3.10.22, actual Flask, exact candidate routing SHA, real-Flask routing smoke 5 groups PASS, offline Discovery API PASS, DB-byte unchanged PASS, and unchanged before/after operating resource snapshots. Codex read the logs but did not run those tests. Earlier Docker-access and incomplete runtime results remain preserved as historical entries.
- No Docker image was built, retagged, or deployed; no operating service, queue, DB, NAS, Jellyfin, Writer socket, or media was changed. Keep `BUILD_CHAIN_COMPATIBILITY=INCOMPLETE`, `NEW_IMAGE_BUILD=NOT_RUN`, `PRODUCTION_CHANGED=NO`, and `DEPLOY=NOT_RUN`.

### NEXT_DECISION

The routing single-source product promotion is complete. Any Docker image build and operational deployment requires separate authorization; until then, the running service remains unchanged.


## DLDWS-001 CT108 DEDICATED BUILDKIT ISOLATION — USER AUTHORIZATION AND ACCESS BLOCK (2026-10-29 KST)

The user explicitly authorizes preparation and verification of a temporary, dedicated BuildKit build environment on existing CT108: a separate Docker bridge and docker-container builder, narrowly scoped firewall rules, bounded resource limits, controlled public DNS/HTTPS and host/private/production-network/IPv6 isolation checks, before/after operating-state comparison, and a precise rollback of only newly created resources and unchanged rules. Reconfirm current state and collision-free network ranges before any change. Preserve the existing builder selection, four DOCKER-USER rules, operating containers/networks, images and caches. Do not use host-network or insecure entitlement bypasses. Do not test against actual NAS, Jellyfin, Writer, DB, or download services. Successful generic network tests alone do not establish Dockerfile RUN isolation.

User-supplied snapshot: CT108 host downloader, Docker 29.7.2, Buildx 0.36.1, default BuildKit 0.32.2 with host worker networking; eight CPUs, 10 GiB RAM and approximately 3.8 GiB available, nearly exhausted 1 GiB swap, approximately 45 GiB Docker filesystem free; bridges 172.17.0.0/16 and 172.18.0.0/16, host LAN 192.168.1.155/24; IPv4 forwarding enabled and FORWARD DROP, IPv6 forwarding disabled and FORWARD ACCEPT. These values are operator-submitted observations, not a current Codex verification.

This authorization does not include a Downloader image build, retag, deployment, Docker daemon restart, existing service/container/network modification, protected worktree changes, product source changes, data or queue access, or changes to contracts, task ID, router, Writer, Stage9 or Stage11. DLDWS-001 remains IN_PROGRESS with required workstreams downloader,discovery-writer-safety. Preserve all prior build/network failure evidence.

Codex preflight: canonical branch e67595cbffd255e2fd6102966270eee2d5801899, common contract 1.0.1, router 1.0.0 and both approved domain contracts 1.0.0 confirmed; the prior protected dirty worktree was not changed. SSH to downloader failed locally at socket creation with Operation not permitted before connection or remote command execution. No new CT108 network, firewall, builder, container or other operational resource was created or changed by this attempt. Current firewall backend, effective rule order, routes, subnet availability, resources and existing builder state remain unverified. Therefore no safe exact firewall rules or rollback identifiers can be inferred from the submitted snapshot alone; environment creation, network tests and BUILD_STEP_ISOLATION remain BLOCKED/INCOMPLETE. NEW_DOWNLOADER_IMAGE_BUILD=NOT_RUN; DEPLOY=NOT_RUN.

NEXT_DECISION: Obtain the current read-only CT108 Docker, routing, firewall and resource facts through the authorized operator session. Construct an exact scoped plan and rollback using the actual rule backend and interfaces; proceed with the already authorized environment preparation only when all safety prerequisites are demonstrable. A future Downloader image build or deployment requires separate approval.


## DLDWS-001 CT108 ISOLATION — OPERATOR FIREWALL SNAPSHOT (2026-10-29 KST)

The user subsequently supplied read-only CT108 command output dated 2026-10-29. It shows only the default docker builder with BuildKit v0.32.2; Docker bridge 172.17.0.0/16, production bridge 172.18.0.0/16, host 192.168.1.155/24, and an IPv6 ULA and link-local addresses. The IPv4 default route goes through 192.168.1.1; the listed IPv6 routes include ULA and link-local networks. The submitted memory snapshot reports about 3.8 GiB available and only 52 KiB swap free, with about 45 GiB filesystem space. These are operator-supplied observations, not a Codex direct inspection or a guarantee of later resource availability.

iptables-nft has four existing Selkies DOCKER-USER rules; preserve them. IPv4 filter INPUT is ACCEPT and FORWARD is DROP, while Docker permits bridge forwarding. IPv6 INPUT and FORWARD are ACCEPT in the submitted snapshot. Docker NAT PREROUTING includes published-port DNAT, including rules without a destination-address restriction for ports 58000 and 58001; hence packets to local host addresses may be DNATed before INPUT and require evaluation before DNAT or equivalent original-destination protection. A new bridge and an INPUT-only rule do not establish host or production-network isolation. Existing bridge/worker coverage, all routing tables and policy rules, cgroup resource limits, nft check-mode permission, and controlled canary test/rollback identity remain unverified.

No CT108 resources were created or changed by Codex. Dedicated network/builder and isolation probes remain NOT_RUN; BUILD_STEP_ISOLATION=INCOMPLETE; NEW_DOWNLOADER_IMAGE_BUILD=NOT_RUN; DEPLOY=NOT_RUN. The isolated build environment remains BLOCKED pending current missing details and an implementation that can prove its packet path and remove only identified new resources. The user has already authorized scoped preparation; the missing requirement is technical evidence, not a new approval for that preparation.


The user then supplied additional read-only CT108 output: Docker context default, cgroup v2/systemd, the four named operational containers running on the production bridge, expected existing validation image ID present, and the listed IPv4/IPv6 route tables and routing rules. The cgroup values printed `memory.max=max`, `memory.current=8553738240`, and `memory.swap.max=max`; this does not by itself establish the parent LXC headroom. `nft --check` produced no diagnostic, but its exit status was not printed, so mutation/check permission is not recorded as PASS. These are user-submitted snapshot results. The effective BuildKit daemon/worker packet path, current firewall-check exit status and safe scoped rollback are still not proven. No builder/network/firewall operations or tests were executed by Codex.


Additional operator read-only output reports `NFT_CHECK_EXIT=0` for a simple, non-mutating nft table syntax check; bridge-nf-call-iptables=1, bridge-nf-call-ip6tables=1, IPv4 forwarding=1, IPv6 forwarding=0. This confirms the reported basic check-mode result only; it does not validate a proposed complete ruleset, a BuildKit worker packet path, or actual runtime isolation. Resource creation and testing remain NOT_RUN.


## DLDWS-001 2026-10-29 DEPLOYMENT RESULT — USER-REPORTED

USER_REPORTED_BUILD=PASS; DOCKERFILE_VALIDATION=PASS; USER_REPORTED_PRODUCTION_DEPLOYMENT=PASS; BROWSER_CONFIRMATION=USER_REPORTED; FEATURE_MATRIX=INCOMPLETE; OPERATIONAL_E2E=NOT_RUN; ROLLBACK_READY=PASS (prepared only); ROLLBACK_EXECUTED=NO; DLDWS-001=IN_PROGRESS.

- The user reports this deployment used canonical source `d52ab3f9139dbd03c41e24739238713c0662d89e`, image `missav-dlp-web:dldws001-20261029-buildonly-v1` (`sha256:68767fbbf26ccf7b0a2a2ef540b1ee5f5c4ad4b16c8c0897afe03bd18a372fc3`), replacing the retained prior image `sha256:dd5d4e96f0292ff931edd8a239387d8de735243d13d942032ac8c8afacce2c77`. The deployed container ID begins `6dd9d58d4178`.
- The user reports Dockerfile validation completed; mounts, principal environment configuration, group GID 988 and network settings were preserved; the authenticated protected endpoint returned HTTP 401; Gluetun and Selkies containers remained running. Immediately before deployment, saved tasks and media-processing processes were both 0.
- The prior image and rollback information were retained at `/opt/missav-dlp-web/backups/dldws001-deploy-20261029-v1`. Temporary build-isolation network and firewall rules were reportedly removed before deployment. Rollback was prepared but not exercised.
- The user confirmed the browser displayed the service. No per-feature browser test results were supplied, so this is not a full feature-matrix PASS. A real download through MP4 conversion and verified final storage remains NOT_RUN.
- These are user-submitted operational results; Codex did not access CT108 or perform production operations for this documentation record. DLDWS-001 remains `IN_PROGRESS` in both required workstreams; no task closure is implied.

### NEXT_DECISION

Separately authorize a small operational check of one real download through MP4 conversion and final-storage verification. Keep the existing image and rollback path available until that check is complete; do not treat browser confirmation or HTTP 401 as end-to-end validation.

## CURRENT USER APPROVAL — DLDWS-001 FINAL FILE-MANAGEMENT NAVIGATION SMOKE PLACEMENT (2026-10-29 KST)

### OBJECTIVE AND APPROVED SCOPE

The user approves only relocating the existing single `RUN python teddy_file_management_navigation_smoke.py` command in `Dockerfile` to immediately after the final `COPY downloader_runtime_overlay/ /app/` and its SHA-256/Python compile checks. Keep exactly one invocation; preserve every other Dockerfile instruction, patch order, product file, and test assertion. Check the effect of removing its earlier pre-overlay position and verify the actual final file layout using the existing navigation smoke plus the minimal existing library UI smoke.

### PROHIBITED SCOPE

No other product or Stage9/11/12 source change, test/assertion edit, duplicate-source integration, patch removal, full Docker image build, operational Docker/NAS/DB/Jellyfin/queue/Writer/subtitle access or mutation, container restart, deployment, contract/router/task-ID change, or protected dirty-worktree change. Preserve DLDWS-001 `IN_PROGRESS` in the required `downloader,discovery-writer-safety` pair and keep other workstream routes unchanged.

### ACCEPTANCE AND NEXT DECISION

In a clean snapshot of the latest canonical branch, prove the Dockerfile has exactly one navigation-smoke invocation immediately following the final overlay hash/compile checks; all other instruction order/content and the overlay manifest remain unchanged; run the navigation smoke and minimal UI regression against the reconstructed final root-plus-overlay file layout; pass `git diff --check` and paired/all-workstream governance validation. Only if all checks pass, promote the Dockerfile-only product change plus these paired records and canonical handoff by normal fast-forward, then read back the remote SHA and changed paths. If the actual final-layout tests cannot run or fail, do not promote the product Dockerfile; record the actual outcome only. `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`. Next decision: separately propose the smallest scope for removing the actual `teddy_generic.py` duplicate.

## DLDWS-001 FINAL FILE-MANAGEMENT NAVIGATION SMOKE PLACEMENT — RESULT (2026-10-29 KST)

CHANGE_SCOPE=PASS; FINAL_UI_SMOKE=PASS; REGRESSION=PASS (2/2); GOVERNANCE=PASS; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO.

The exact approval was registered in the paired DLDWS-001 workstream records and canonical handoff at normal-fast-forward commit `0e272c22f4cd1bee3c9ad4c5cbb965028459e979`. The only product diff is the existing `RUN python teddy_file_management_navigation_smoke.py` moved from the post-patch/pre-overlay section to immediately after final overlay copy, SHA-256 and compile checks (new line 173); its invocation count remains one. Every other Dockerfile line and order is unchanged, `git diff --check` passes, and the overlay manifest remains byte-identical at SHA-256 `396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985`.

In an isolated offline `/app` reconstruction using the repository templates followed by `downloader_runtime_overlay/`, the final `templates/index.html` matched the overlay source at SHA-256 `4d379e37c76e25781ea4eda8d169af5f24d70a4d53ef74808dc088c37b85766f`; the existing `teddy_file_management_navigation_smoke.py` and `teddy_library_ui_smoke.py` both passed (2/2) under Python 3.13.5. The UI files read by these smokes are not changed by the intervening patch scripts; the final overlay replaces `index.html`. No Docker image was built and these checks do not prove a complete Docker build.

Moving the navigation smoke means it no longer checks the post-patch, pre-overlay root `index.html`; `teddy_verify_build.py final` remains in its original position and does not contain File Management-specific assertions. The final runtime `index.html` is supplied by the overlay and passed the relocated smoke. This is the bounded validation-target change; intermediate build output is not claimed as separately navigation-smoke-verified.

### NEXT_DECISION

Before any `teddy_generic.py` duplicate removal, authorize a separate minimal integration scope. The current root and overlay files differ materially (root SHA-256 `b8dc7049787d68bee278ff35e691457ea5ad4219b849e3bd2020d2989766f3b7`; overlay SHA-256 `f19362ebeecf6d517c7acbe97629c2c34f97017957c0a324d090fc45b6abf339`). The overlay imports `teddy_download_safety.py` and adds storage reservation, local yt-dlp artifact paths, source retention and MP4-queue handoff. Docker build stages and `teddy_verify_build.py runtime` import the root module before overlay copy; `teddy_patch_split_storage.py` and `teddy_patch_proxy_pool.py` mutate the root file. A safe proposal must preserve those build-time consumers and the safety dependency, then verify mocked yt-dlp success/failure, storage/publication boundaries, MP4 handoff and the final overlay manifest. A one-file copy/delete is not safe.

## CURRENT USER APPROVAL — DLDWS-001 GENERIC SINGLE-SOURCE ISOLATED CANDIDATE (2026-10-29 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user approves an isolated implementation and regression-verified candidate consolidating `teddy_generic.py` around the exact existing final runtime-overlay bytes. Allowed product candidate paths are root `teddy_generic.py`, deletion of `downloader_runtime_overlay/teddy_generic.py`, `teddy_patch_split_storage.py`, and `Dockerfile`. Copy the unchanged safety module earlier in Dockerfile if required; reuse the existing proxy patch already-applied recognition. Adjust only the generic part of the split-storage patch, preserving its entrypoint/bootstrap effects. Record the final-runtime baseline before implementation and preserve download/options/routing/local paths/reservations/pause/cancel/error/MP4/source-retention/local-complete/NAS publication boundaries.

### PROHIBITED_SCOPE

Do not change `teddy_patch_proxy_pool.py`, `teddy_verify_build.py`, the ten-entry overlay manifest, other product/UI/Writer/Stage9/11/12 sources, policies, contracts, routing, or task ID. An additional required product change is DESIGN_BLOCKED. No product GitHub promotion, full image build, production Docker/network/service/data access or mutation, real downloads/remux/NAS/Jellyfin/model operations, or changes to protected worktrees/candidates/images/evidence/backups. DLDWS-001 remains IN_PROGRESS in downloader,discovery-writer-safety (contracts 1.0.0; common 1.0.1).

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Register this same approval in both paired ACTIVE_WORK files and canonical handoff, validate governance/diff and normal fast-forward/readback before implementation. Use a new isolated workspace. Preserve exact final generic bytes and manifest hashes; check pre-overlay/final syntax/imports, unchanged proxy patch and adjusted split-storage behavior, representative synthetic mocked-yt-dlp success/failure/storage/pause/cancel/MP4/local-publication/source-preservation cases, and protected Stage/Writer boundaries. Prefer existing checks; distinguish Python 3.10 execution from Python 3.13-only results and static checks from full builds. Preserve the candidate, diff, hashes, baseline and actual results; document only actual outcomes. PRODUCT_PROMOTION=NOT_RUN; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO. A later product promotion requires a separate user decision based on the verified candidate and any remaining gaps.

## DLDWS-001 GENERIC SINGLE-SOURCE CANDIDATE — BASELINE REGRESSION BLOCKED (2026-10-29 KST)

GOVERNANCE=PASS; CANDIDATE_SCOPE=PASS (no product changes); SINGLE_SOURCE_INTEGRATION=BLOCKED; GENERIC_SOURCE_IDENTITY=PASS (unchanged baseline); PATCH_CHAIN_COMPATIBILITY=INCOMPLETE; FUNCTION_REGRESSION=FAIL (baseline synthetic local publication); PYTHON_310_VALIDATION=INCOMPLETE; MANIFEST=PASS (baseline final-layout 10/10 only); STAGE_BOUNDARIES=PASS (source invariance only); PRODUCT_PROMOTION=NOT_RUN; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO.

- Exact candidate-only authorization was fast-forwarded/read back at `83809cfdb586bcfdcce8306530461da2c78db4b3` before baseline execution. The clean snapshot exactly matched canonical `6173c78064582ef41323daa64977c5cc7b707446`. No product candidate was implemented because a required baseline case failed first. Root/overlay generic, Dockerfile, split-storage/proxy patches, verifier, manifest and all Writer/Stage9/11/12 product sources remain unchanged.
- Baseline final generic SHA-256 is `f19362ebeecf6d517c7acbe97629c2c34f97017957c0a324d090fc45b6abf339`; 16 function definitions and tracked-file hashes were recorded before testing. An offline root-plus-overlay layout passed all ten existing manifest hashes. No candidate-layout or patch-chain execution PASS is claimed.
- Python 3.13.5 executed the exact baseline generic with actual safety/storage/routing/MP4-queue modules, mocked yt-dlp and synthetic temporary files only. Twelve scenario groups completed their assertions (options/download limit; Direct/Proxy/VPN local completion; unknown-size progress; general/network/storage/reservation failures; pause/cancel; real durable MP4 enqueue). The thirteenth group failed in local publication/retry; the last empty-result case and further patch/import/global-worker checks were not run. This is not a complete regression PASS or real yt-dlp/FFmpeg/NAS execution.
- The failure is in the unchanged baseline local-filesystem backend: `ensure_download_start_space(home_dir)` leaves the required `.teddy-storage-guard.lock` file. `teddy_generic.py:385-408` collects it as a completed output because it is a regular file not matching the partial-file exclusions. Actual `publish_pending_task()` then passes this zero-byte internal lock to `atomic_publish_noclobber()`, which correctly rejects it; publish-only retry fails again on the same lock. Existing synthetic media/fragment data and the synthetic destination were protected. The initially caught storage error was therefore not evidence that the intended media-collision branch was reached. The failed publication scenario is not classified as PASS. No operational backend was accessed or diagnosed.
- Available Python 3.10 fails importing standard-library `hashlib`; host Flask, yt-dlp and curl_cffi are absent. No interpreter repair, package installation, Docker access or permission bypass was attempted. Python 3.10 and real dependency imports remain unverified.
- Preserved workspace: `/tmp/dldws001-generic-20261029-zxl2005t`; baseline source/runtime layout, 16-function hash baseline, unchanged runner and failure log: `/tmp/dldws001-generic-evidence-20261029-zxl2005t`. Runner SHA-256 `70d6abe86dbd6b7b4cf1dc7785a285e474b1ddcdb9d8bf538da545615f9cee9c`; baseline log SHA-256 `38a192fed42313c9f8542f863f64895f9523ba8403f4c295232a6c4c98850a20`. These are temporary filesystem evidence paths, not a permanent production backup.

### NEXT_DECISION

Separately approve investigation and a minimal fix for generic completed-output selection so internal safety lock files are not treated as publishable media/sidecars, while retaining lock lifetime and user-file protection. Then rerun the failed baseline case and resume the already bounded single-source candidate only after the baseline is valid. Do not weaken publication validation, delete lock files, alter the reserve, modify assertions to hide the failure, or silently change the required final generic bytes. A usable Python 3.10 environment is also needed to close runtime validation. No product promotion or deployment is authorized.

## CURRENT USER APPROVAL — DLDWS-001 INTERNAL STORAGE LOCK EXCLUSION CANDIDATE (2026-10-29 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user authorizes only an isolated candidate fix for the confirmed .teddy-storage-guard.lock being mistaken for a completed download output during local publication. Candidate product changes are limited to downloader_runtime_overlay/teddy_generic.py and the corresponding generic hash entry in downloader_runtime_overlay/dldws001-source-sha256.txt. Exclude only the exact lock path reported by the existing teddy_download_safety.storage_lock_path() helper, if its canonical path semantics are confirmed. Keep the lock file in place and unchanged; preserve ordinary video and valid sidecar discovery, storage reservation, MP4 handoff, publication verification, collision protection, and retry behavior. This is an isolated fix only; generic duplicate consolidation remains a separate phase.

### PROHIBITED_SCOPE

Do not change root teddy_generic.py, Dockerfile, patch scripts, Writer, Stage9/11/12, tests outside minimal synthetic validation material, task/queue policies, contracts, routing, or task IDs. No real downloads, Docker image build, production deployment, NAS/DB/Jellyfin/operational queue access or writes, media deletion, or changes to protected worktrees, candidates, images, evidence, or backups. Product GitHub promotion is not authorized. DLDWS-001 remains IN_PROGRESS in both downloader,discovery-writer-safety workstreams (domain contracts 1.0.0; common contract 1.0.1).

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Before implementation, register this same scope in both paired ACTIVE_WORK files and canonical handoff; pass governance and git diff --check, then normal fast-forward and remote readback. Use a fresh isolated workspace. Reuse the preserved baseline failure evidence (baseline overlay generic SHA-256 f19362ebeecf6d517c7acbe97629c2c34f97017957c0a324d090fc45b6abf339; baseline manifest SHA-256 396e4e7de18e04d1fa5ad0215fc2032c2cf3e6a6e341c34fb9055b4bbb416985). Verify the lock is excluded yet preserved; video and normal sidecars remain publishable; unrelated collisions still fail without clobbering; retry safety remains; representative prior download, pause/cancel, storage-reservation, and MP4 scenarios do not regress; and the final overlay manifest has 10/10 matches. Reuse Python 3.13 synthetic validation; Python 3.10 is INCOMPLETE if no working environment is available. Preserve the candidate and evidence. PRODUCT_PROMOTION=NOT_RUN; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO. After candidate validation, ask separately whether to promote it and later resume generic single-source consolidation.

## DLDWS-001 INTERNAL STORAGE LOCK EXCLUSION — ISOLATED CANDIDATE RESULT (2026-10-29 KST)

ROOT_CAUSE=CONFIRMED; FIX_SCOPE=PASS (candidate only); BASELINE_FAIL_REPRODUCED=PASS (reused exact prior failure evidence); POST_FIX_REGRESSION=PASS (8/8 groups on Python 3.13.5); LOCK_FILE_PRESERVED=PASS; NO_CLOBBER=PASS; MANIFEST=PASS (10/10); PYTHON_310=INCOMPLETE; GOVERNANCE=PASS; PRODUCT_PROMOTION=NOT_RUN; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO.

- The candidate changed only downloader_runtime_overlay/teddy_generic.py and downloader_runtime_overlay/dldws001-source-sha256.txt. The collector now excludes only a regular file whose basename and canonical path match teddy_download_safety.storage_lock_path(home_dir); the lock is not removed, moved, or rewritten. Generic SHA-256 is a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07; manifest SHA-256 is 0a657355d7f02d5552bea339d09c60b6b09d3e67486c4c436493f5f57392185c. The root teddy_generic.py remains unchanged.
- The pre-change generic still matches the preserved baseline SHA-256 f19362ebeecf6d517c7acbe97629c2c34f97017957c0a324d090fc45b6abf339, and the prior failing log remains at /tmp/dldws001-generic-evidence-20261029-zxl2005t/baseline-regression.log (SHA-256 38a192fed42313c9f8542f863f64895f9523ba8403f4c295232a6c4c98850a20). This is reused historical execution evidence; the baseline failure was not rerun.
- A copied, bounded synthetic runner against the reconstructed final overlay passed 8 groups: format/options and download limit 4, direct success, disk-space and reservation failures, pause, cancel, MP4 queue handoff, and local publication with retry. yt-dlp was a test double; all files/backends were temporary and no network or subprocess was allowed. During the initial post-fix run, the test assumed sidecar iteration order and failed after a preceding sidecar had already published. The fixture was corrected to collide on the first listed sidecar; no product code changed between runs. The corrected run proved the existing sentinel and source were preserved, publish-only retry completed without a second extraction, both video and normal sidecars were present with expected bytes, and the guard lock's device/inode/size/mtime/SHA remained unchanged through publication and retry.
- The candidate final-layout SHA-256 manifest check passed all 10 entries. Python 3.10.22 is installed but its standard-library import of hashlib fails (ModuleNotFoundError); no Python repair or package installation was attempted. Validation therefore remains Python 3.13.5 only, without a full Docker build, real yt-dlp/FFmpeg, NAS, or production execution.
- Isolated candidate: /tmp/dldws001-lock-exclusion-20261029-wF6DSu. New test evidence and results: /tmp/dldws001-lock-exclusion-evidence-20261029-YjGykm (runner SHA-256 9c7381cbbfd7bb51fd0690a2e7bc20c05ed0a9b24d3bb4b4bc5bec0f74ed40e3; results SHA-256 5299b867aed4b4a53b169f8b94442500e23b0a2034abd794de109db9116fe2ee). The prior baseline candidate/evidence were not modified.

### NEXT_DECISION

Review whether to promote the two-path lock-exclusion candidate. Generic single-source consolidation remains a separate stage; this result does not approve it. No image build or production deployment was performed.

## CURRENT USER APPROVAL — DLDWS-001 PROMOTE VERIFIED STORAGE LOCK EXCLUSION CANDIDATE (2026-10-29 KST)

### OBJECTIVE AND APPROVED_SCOPE

The user explicitly authorizes promotion to the canonical branch of the previously verified two-path internal storage lock exclusion candidate. Product changes are limited to downloader_runtime_overlay/teddy_generic.py and downloader_runtime_overlay/dldws001-source-sha256.txt, with exact candidate SHA-256 values respectively a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07 and 0a657355d7f02d5552bea339d09c60b6b09d3e67486c4c436493f5f57392185c. Reconfirm candidate identity and the preserved 8/8 evidence; rerun only a minimal synthetic check if the evidence is uncertain. Register this approval in both paired ACTIVE_WORK files and canonical handoff, pass governance and diff checks, then perform normal fast-forward/readback before product promotion.

### PROHIBITED_SCOPE

No new behavior, generic single-source consolidation, root teddy_generic.py change, Dockerfile/patch change, image build, operational deployment, real download, NAS/DB/Jellyfin/queue/media write, Stage9/11/12 or Writer change, contract/router/task-ID change, protected dirty-worktree change, or deletion of candidate/evidence/backup. Only the two approved product paths and the paired Downloader/Discovery Writer Safety ACTIVE_WORK files plus canonical CURRENT_HANDOFF may change. DLDWS-001 remains IN_PROGRESS in both required workstreams (domain contracts 1.0.0; common contract 1.0.1). BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Before promotion, confirm current remote HEAD, registered task/contract scope, exact candidate hashes, exact two-path product diff, unchanged root generic and protected stage boundaries, preserved 8/8 synthetic regression evidence, final manifest 10/10, Python 3.10 status, governance, and git diff --check. Push only by normal fast-forward from the latest canonical HEAD and read back the commit, changed paths, and both product SHA-256 values. If any hash, scope, or remote state differs, stop without substituting or rewriting a candidate. Product promotion does not mean image build or operational deployment. After promotion, separately decide whether to resume generic single-source consolidation.

## DLDWS-001 VERIFIED INTERNAL STORAGE LOCK EXCLUSION — CANONICAL PROMOTION RESULT (2026-10-29 KST)

GOVERNANCE=PASS; PROMOTION=PASS; PRODUCT_DIFF=PASS (2 approved paths); GENERIC_SHA256=a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07; MANIFEST_SHA256=0a657355d7f02d5552bea339d09c60b6b09d3e67486c4c436493f5f57392185c; REGRESSION=PASS (preserved 8/8 synthetic evidence revalidated by hashes, not rerun); REMOTE_PUSH=PASS; REMOTE_READBACK=PASS; PYTHON_310=INCOMPLETE; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO.

- Product commit: `d18d2b65d1cc2e8910839b8dc94ff0eb78a8c2bb`, a normal fast-forward from approval registration `4cd873af8c09a96ca8d31af7e1b87a5a4637ea45`. Remote readback confirmed exactly the two approved product paths and candidate file contents. Root `teddy_generic.py` remains unchanged.
- The overlay generic excludes only the canonical regular storage guard file identified by `teddy_download_safety.storage_lock_path(home_dir)`; it leaves the lock in place. The candidate diff has no other behavior change. The updated 10-entry final-layout manifest passes 10/10.
- The preserved Python 3.13.5 synthetic runner and result JSON hashes were rechecked; the recorded 8 groups remain historical execution evidence and were not repeated. Preserved baseline failure log SHA-256 remains `38a192fed42313c9f8542f863f64895f9523ba8403f4c295232a6c4c98850a20`. Python 3.10 remains incomplete because the prior environment could not import standard-library `hashlib`; no repair was attempted.
- No Docker image build, operating deployment, real download, NAS/DB/Jellyfin write, or operational service change occurred. DLDWS-001 remains `IN_PROGRESS` in both selected workstreams; contracts, router and other workstream states are unchanged.

### NEXT_DECISION

Consider resuming the separate `teddy_generic.py` single-source consolidation candidate. This promotion does not approve that work or an operating deployment.

## CURRENT USER APPROVAL — DLDWS-001 GENERIC SINGLE-SOURCE RESUMPTION (2026-10-29 KST)

### OBJECTIVE AND APPROVED_SCOPE

Implement and validate an isolated generic single-source candidate based on canonical 81f5072d1951404633e33af6e0ce2978b686083d. Preserve the exact latest final generic SHA-256 a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07, including storage-guard exclusion. Candidate product changes are limited to root teddy_generic.py, removal of downloader_runtime_overlay/teddy_generic.py, teddy_patch_split_storage.py and Dockerfile. Supply the unchanged overlay safety module before initial generic imports; retire only generic mutation in the split-storage patch while preserving entrypoint/bootstrap patch behavior. Reuse the unchanged proxy-pool patch's already-applied route-label handling. Keep the ten-entry manifest, other patch order and final UI checks unchanged.

### PROHIBITED_SCOPE

No product canonical promotion, full image build, deployment, production Docker/service/data access or mutation, real download/remux/NAS/DB/Jellyfin operation, generic behavior/policy change, other product/patch/UI change, Writer or Stage9/11/12 change, protected tree/evidence/backup alteration, Python repair/install, contract/router/task-ID change. Additional required product paths or unproved functional equivalence stop the candidate. DLDWS-001 remains IN_PROGRESS in downloader,discovery-writer-safety; domain contracts 1.0.0 and common contract 1.0.1 remain unchanged.

### ACCEPTANCE_CRITERIA AND NEXT_DECISION

Register this identical scope in both paired ACTIVE_WORK files and canonical handoff; pass governance/diff and normal fast-forward/readback before implementation. In a fresh clean canonical source snapshot, verify initial imports, existing proxy patch, adjusted split-storage and unchanged entrypoint/bootstrap effects, runtime/final verifier conditions, final generic identity and manifest 10/10. Reuse bounded synthetic regression for options, routing, download4, storage failures, pause/cancel/errors, MP4 handoff/global1 boundary, source/sidecar/lock preservation and no-clobber/publication retry. Mark only newly executed cases as current PASS; distinguish Python3.13 from working Python3.10 and static/patch checks from a full build. Preserve exact diff, hashes and evidence. PRODUCT_PROMOTION=NOT_RUN; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO. Separately review the validated candidate and remaining verification gaps before product promotion.

## DLDWS-001 GENERIC SINGLE-SOURCE RESUMPTION — ISOLATED CANDIDATE RESULT (2026-10-29 KST)

GOVERNANCE=PASS; CANDIDATE_SCOPE=PASS (four approved product paths in isolated candidate only); SINGLE_SOURCE=PASS; FINAL_GENERIC_SHA256=a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07; PATCH_CHAIN=PASS (offline source-patch replay, not full build); FUNCTION_REGRESSION=PASS (14/14 newly executed synthetic groups, Python 3.13.5); LOCK_EXCLUSION=PASS; MANIFEST=PASS (candidate final layout 10/10, unchanged manifest); PYTHON_310=INCOMPLETE; STAGE_BOUNDARIES=PASS (source invariance only); PRODUCT_PROMOTION=NOT_RUN; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO.

- Authorization was normally fast-forwarded/read back at ead3132b678c59f3be53afa95123d96be7be3f66 before product work. The fresh source snapshot matched the complete canonical 81f5072 tree. Candidate: /tmp/dldws001-generic-resume-20261029-acl_wc9x. Evidence: /tmp/dldws001-generic-resume-evidence-20261029-_5t5z3u2. Existing worktrees, previous candidates/evidence and operational resources were not changed.
- Root teddy_generic.py is byte-identical to the latest approved overlay source; the duplicate overlay file is removed only in the candidate. Dockerfile adds an early copy of the unchanged safety module; every prior instruction and final UI check retains its order/content. The split-storage patch retires only generic mutation and its unused constant/call. Its entrypoint/bootstrap functions retain identical ASTs, and replayed pre-overlay entrypoint/bootstrap output bytes match the unchanged baseline. Proxy patch, verifier, manifest, other overlay files and Writer/Stage sources remain unchanged.
- Baseline and candidate each replayed 33 existing source-mutation/check steps, including the unchanged proxy patch (already-applied), split-storage, runtime verifier and final verifier. Final runtime Python files/templates match between layouts, excluding the intentionally edited build patch source. The initial candidate generic/safety import and runtime verifier used minimal yt-dlp/curl_cffi import doubles because actual third-party dependencies are unavailable; these do not prove real dependency compatibility. Preliminary runner invocation/syntax errors were corrected in evidence copies before the completed replay; no product assertion failure or product fix was hidden.
- The existing synthetic runner was reused with added calls to its already-defined Direct/Proxy/VPN, unknown-size and error scenarios, plus one cross-process MP4 lock boundary probe. Fourteen groups passed: options/download4, three route-mode completions, unknown-size progress, general/network errors, disk/reservation failures, pause/cancel, durable MP4 handoff, publication/no-clobber/publish-only retry, and MP4 exclusion/release. Tests used temporary files and mocked yt-dlp; no real network, media conversion or NAS was used. The exact internal lock remained unchanged and excluded while video/subtitle/metadata sidecars were retained. The previous 8/8 result remains historical evidence.
- Candidate SHA-256: generic a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07; split-storage patch d4e48c68be92eb34639518eff0c71fa788bc436e9cff65e8ae01f29668e6d8b7; Dockerfile 46111fbe2b3c2579eaefe445a543629d735a732fa221bf26a66399ba046460f5. Manifest remains 0a657355d7f02d5552bea339d09c60b6b09d3e67486c4c436493f5f57392185c. Python 3.10 still fails importing hashlib and was not repaired. Full Docker build, real dependencies and operational E2E remain unverified.

### NEXT_DECISION

Review this preserved candidate and the Python 3.10/real-dependency/full-build gaps before separately authorizing product promotion. No candidate product source is promoted by this documentation result. DLDWS-001 remains IN_PROGRESS in the required pair; all contracts, router and independent tasks are unchanged.


## DLDWS-001 TEDDY_GENERIC SINGLE-SOURCE PROMOTION AUTHORIZATION (2026-10-29 KST)

AUTHORIZATION=PASS; PRODUCT_PROMOTION=AUTHORIZED (exact four product paths); PYTHON_310=INCOMPLETE; NEW_IMAGE_BUILD=NOT_AUTHORIZED; DEPLOY=NOT_AUTHORIZED; PRODUCTION_CHANGED=NO.

- The user explicitly authorized promoting the preserved isolated candidate `/tmp/dldws001-generic-resume-20261029-acl_wc9x` after recording this scope and confirming the normal fast-forward/readback. Evidence is preserved at `/tmp/dldws001-generic-resume-evidence-20261029-_5t5z3u2`; its 16-entry SHA-256 manifest rechecked 16/16 (manifest SHA-256 `e5357c89fdf67c0d03292108af2a69aac6ca13185e5ab70d6e1a409af3e625a3`).
- The only authorized product paths are `teddy_generic.py` (SHA-256 `a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07`), deletion of `downloader_runtime_overlay/teddy_generic.py`, `teddy_patch_split_storage.py` (SHA-256 `d4e48c68be92eb34639518eff0c71fa788bc436e9cff65e8ae01f29668e6d8b7`), and `Dockerfile` (SHA-256 `46111fbe2b3c2579eaefe445a543629d735a732fa221bf26a66399ba046460f5`). The existing overlay manifest is not to change (SHA-256 `0a657355d7f02d5552bea339d09c60b6b09d3e67486c4c436493f5f57392185c`).
- Promotion relies on the already-recorded candidate verification: 14/14 synthetic regression groups on Python 3.13.5, 33-step offline source-patch replay, final overlay manifest 10/10, and exact generic source identity. This is existing candidate evidence, not a new test run. The runner used third-party import doubles; actual dependency compatibility and Python 3.10 remain unverified. Full Docker image build is not part of this authorization.
- Preserve Downloader and Discovery Writer Safety as `DLDWS-001 / IN_PROGRESS`, contract versions 1.0.0, and `REQUIRES_WORKSTREAMS: downloader,discovery-writer-safety`. Stage9/Stage11/Stage12, Writer implementation, runtime services, existing worktrees and evidence remain out of scope. No production data or service may be changed. After approval readback, promote only the exact four candidate product paths by normal fast-forward, then record actual hashes/results in these paired ACTIVE_WORK files and CURRENT_HANDOFF. `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.

### NEXT_DECISION

After product-source readback, separately decide whether to run a Python 3.10 isolated Docker build with real external dependencies and focused validation. Promotion alone is not an operational feature-pass or deployment.


## DLDWS-001 GENERIC SINGLE-SOURCE PRODUCT PROMOTION — REMOTE READBACK PASS (2026-10-29 KST)

GOVERNANCE=PASS; PRODUCT_PROMOTION=PASS; PRODUCT_DIFF_SCOPE=PASS (exactly four product paths); SINGLE_SOURCE=PASS; FINAL_GENERIC_SHA256=a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07; PATCH_CHAIN=PASS (recorded 33-step offline source-patch replay, not a full image build); FUNCTION_REGRESSION=PASS (recorded 14/14 synthetic groups on Python 3.13.5; evidence rechecked, not rerun); MANIFEST=PASS (candidate final layout 10/10; manifest unchanged); REMOTE_READBACK=PASS; PYTHON_310=INCOMPLETE; BUILD=NOT_RUN; DEPLOY=NOT_RUN; PRODUCTION_CHANGED=NO.

- Authorization registration was committed/read back at `c8913731aa298d797f6ea7440f30d2802867d852`; product promotion commit `81b65bb59894749664663dbd63d318d8d56d90ac` is its direct child and contains only `Dockerfile`, `teddy_generic.py`, `teddy_patch_split_storage.py`, and deletion of `downloader_runtime_overlay/teddy_generic.py`. Ref update used `force=false` and expected the authorization HEAD.
- Remote readback matched the approved candidate bytes: `teddy_generic.py` SHA-256 `a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07`; `teddy_patch_split_storage.py` `d4e48c68be92eb34639518eff0c71fa788bc436e9cff65e8ae01f29668e6d8b7`; `Dockerfile` `46111fbe2b3c2579eaefe445a543629d735a732fa221bf26a66399ba046460f5`. The duplicate overlay generic path is absent. The manifest remains byte-identical at SHA-256 `0a657355d7f02d5552bea339d09c60b6b09d3e67486c4c436493f5f57392185c`.
- Existing evidence at `/tmp/dldws001-generic-resume-evidence-20261029-_5t5z3u2` was rechecked: all 16 entries match its manifest (SHA-256 `e5357c89fdf67c0d03292108af2a69aac6ca13185e5ab70d6e1a409af3e625a3`). Its recorded verification includes the 33-step patch replay, candidate final manifest 10/10, and 14/14 synthetic regression groups. Tests were not rerun for this promotion. The synthetic runner used dependency doubles; actual external dependency compatibility is unverified. Python 3.10 remains incomplete (`hashlib` import unavailable in the prior environment); it was not repaired.
- Selected-workstream governance check passed for `downloader,discovery-writer-safety / DLDWS-001`; all-workstreams structural validation and governance smoke passed (21/21). No Stage9/11/12 or Writer source, operational service, Docker image, database, queue, NAS, Jellyfin, or media data was changed.

### NEXT_DECISION

Separately authorize a Python 3.10 isolated Docker build and real-dependency/core validation if desired. This source promotion does not establish a fresh full build or operational feature pass. `BUILD=NOT_RUN`; `DEPLOY=NOT_RUN`.


## DLDWS-001 PYTHON 3.10 ISOLATED DOCKER BUILD — AUTHORIZED SCOPE (2026-10-29 KST)

AUTHORIZATION=PASS; SOURCE_SHA=af7974b3db43be08b91c8c80b443458a936bfb65; BUILD=AUTHORIZED_ONLY_AFTER_SAFETY_PREFLIGHT; PRODUCTION_DEPLOY=NOT_AUTHORIZED.

- The user authorizes one isolated Docker build from a clean source snapshot of exactly `teddy-subtitle-stage11` commit `af7974b3db43be08b91c8c80b443458a936bfb65`, using the existing Dockerfile and requirements, Python 3.10 dependencies, existing build patches/smokes, and the existing overlay manifest. Use a unique `buildonly` image tag; preserve every operating image/container, tag, volume, network and builder configuration.
- Before building, verify the execution host, Docker daemon/context and builder; operating container/image identity; available memory/storage; and a previously validated isolated build route. The source context must be an independently constructed clean snapshot of this exact commit and checked for excluded `.git`, environment secrets, tokens, logs, personal data, backups and media. Do not use a dirty worktree or operating directory as context.
- The build is permitted only if builder/RUN network isolation from operating networks and host resources, bounded resource capacity, public dependency access, and exact cleanup targets are evidenced. Any uncertainty blocks the build. No Docker permission bypass, daemon restart, builder/network/firewall reconfiguration, proxy/VPN changes, or unapproved source change is authorized by this record.
- If these gates pass, verify in the image real Python 3.10, `hashlib`, `yt_dlp`, `curl_cffi`, Flask, and the actual generic/safety/MP4 modules; all existing Dockerfile build smokes; root generic SHA-256 `a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07`; final overlay manifest 10/10; and bounded synthetic core regression without external downloads, operating mounts, secrets, NAS, Jellyfin, or real media operations. Preserve the new image and logs. A successful build is not production deployment or full operational E2E.
- Keep DLDWS-001 `IN_PROGRESS` jointly routed through `downloader,discovery-writer-safety`, each contract v1.0.0; do not change contracts, router, task ID, other workstreams, Stage9/11/12, Writer, production code/data/services. `DEPLOY=NOT_RUN` is mandatory. This authorization only covers isolated build and image validation after safety checks.


## DLDWS-001 PYTHON 3.10 ISOLATED DOCKER BUILD — PREFLIGHT BLOCKED (2026-10-29 KST)

GOVERNANCE=PASS; SOURCE_SHA=PASS (`af7974b3db43be08b91c8c80b443458a936bfb65`); EXECUTION_ENVIRONMENT=ISOLATED (CT108 identity not established); BUILD_CONTEXT_SAFETY=BLOCKED; BUILD_ISOLATION=BLOCKED; PYTHON_310=NOT_RUN; REAL_DEPENDENCIES=NOT_RUN; DOCKER_BUILD=BLOCKED; BUILD_SMOKES=NOT_RUN; GENERIC_SHA256=a5ea703022bcfaf50878e49e5eac47e75eb1dcaab979024e4b22119dfcac7c07 (canonical source; no image verification); MANIFEST=SOURCE_FILE_UNCHANGED / IMAGE_CHECK_NOT_RUN; CORE_REGRESSION=NOT_RUN; IMAGE_ID=NONE; PRODUCTION_CHANGED=NO; DEPLOY=NOT_RUN.

- The user-approved scope was registered in this paired ACTIVE_WORK and CURRENT_HANDOFF at `6d2b7f231466972b93d693ff1b9f77c6ea131d70`, a normal fast-forward from the confirmed `af7974b3db43be08b91c8c80b443458a936bfb65`; remote readback confirmed all three records before this result was added.
- Read-only execution checks: `hostname`, `pwd`, Git root/branch/origin/status, PID 1, container virtualization, network namespace links, Docker executable and context succeeded. Hostname was `downloader`, but PID 1 was `codex`, virtualization reported `lxc`, and the Git worktree was `/tmp/downloader-stage11-wx001` on `codex-stage11-wx001-20261014` with 57 dirty paths; it is not the clean canonical source tree and was not used as a build context. The Docker context resolved to `default`; Docker socket was `root:nogroup` mode 0660. `docker info --format '{{.ServerVersion}}'` failed with exit 1: permission denied on `/var/run/docker.sock`. `docker buildx ls` showed only the default builder in error state because the Docker API was inaccessible.
- Consequently CT108 identity, daemon/builder configuration, operating container/image state, isolated builder network/RUN network separation, public dependency access, and usable host resource headroom could not be verified. No clean build context or test container was created; no image build was attempted. No Docker permissions, builders, networks, firewall rules, operating containers, images, volumes, or product source were changed. The displayed hostname alone is not treated as proof of CT108.
- The canonical source commit and product promotion remain intact. The previous candidate record (14/14 synthetic cases on Python 3.13.5 with dependency doubles, offline patch replay, and manifest layout 10/10) is historical evidence only; none was reclassified as a current image test. Python 3.10 and actual dependency imports remain untested in this run.

### NEXT_DECISION

Provide an explicitly authorized execution environment with access to the already approved isolated builder, or another verifiable isolated builder route. Re-run the read-only daemon/network/resource preflight there before creating a clean snapshot or starting a build. Do not use SSH, alter Docker socket permissions, or weaken isolation to bypass this block. Production deployment remains a separate approval.
