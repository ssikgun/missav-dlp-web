Warning: truncated output (original token count: 624336)
... 1448765 bytes omitted ...

## 2026-12-07 KST — Review sidecar 정리 인계 경계

Stage12 최종 자막이 게시된 뒤 Review sidecar를 정리하는 작업은 아직 구현하거나 운영에 적용하지 않았습니다. CT108 private candidate의 임시 Review ledger에는 `plan.json`·`publication.json`·`result.json`이 있지만 durable queue row와 visible marker가 ledger 위치를 가리키지 않아, 정본 Stage12 코드가 유일한 최초 `PUBLISHED` receipt를 안전하게 찾을 수 없습니다. 랜덤 임시 디렉터리를 추측 검색해 삭제 대상으로 삼지 마세요.

다음 구현은 canonical Review queue에 proof별 영수증 index를 영속화하고 queue drain/exporter가 `RETIRED` marker를 먼저 읽도록 하는 것입니다. 그 뒤 기존 Stage12 신규 게시와 SHA-bound 교체 완료 경로에 동일한 exact-hash/no-follow retirement를 연결합니다. 별도 검증 도구를 늘리지 말고 기존 receipt/status smoke만 필요한 경계에 사용합니다. 운영 서비스, NAS/Jellyfin 파일, HODV-22112, SORA-613은 건드리지 않았습니다. 상세 판정은 [Stage11 ACTIVE_WORK](../../governance/stage11/ACTIVE_WORK.md)의 최상단 기록을 확인하세요.

---

## 2026-12-06 KST — Focused audio-dispute review attempt did not return a decision

One user-approved targeted Codex CLI attempt used saved source-bound ASR text and adjacent cue context through the isolated tools-off runner. The CLI exited nonzero; no structured response or receipt was produced, and remote processing is unknown. No new ASR/translation generation, subtitle materialization, or NAS/Jellyfin write occurred. This is not a semantic review pass. The failure record does not retain stderr, so the exact cause remains unknown. Preserve the unresolved state and do not retry automatically; diagnose the failure before requesting a new bounded attempt.

## 2026-12-06 KST — Bounded one-title review pilot executed and closed

A pinned CT108 review-pilot package was activated once for its approved private input. systemd ran the service successfully; it recognized the existing durable REVIEW_TRACK_VISIBLE proof and the receipt showed the existing Korean review file was skipped. No subtitle generation, NAS write, or Jellyfin update occurred. The timer was then stopped and disabled, and the ENABLE gate was removed. The pilot unit files remain installed but gated. The production generation timer remains inactive/disabled and the current production release is unchanged. This confirms bounded service launch and idempotent recognition of a completed item; it does not prove recovery of a newly pending item or end-to-end generation. Do not restart the completed queue. A durable review queue and final promotion with an eligible corrected result remain separate steps.

## 2026-12-06 KST — Scheduled one-title review queue pilot

Candidate 6808561 in the private CT108 scheduled-pilot bundle adds separate service and timer units for a single approved private title. Transient systemd timers automatically verified an existing review track; the next scheduled tick skipped the completed proof via its durable marker. Earlier private runs proved publication and visibility-pending recovery. This scheduled run reused already visible subtitles and did not start ASR, translation, or the production subtitle timer. Next: review activation and rollback for the operational queue, and use an eligible corrected artifact for final promotion.

## 2026-12-06 KST — Private queue publishes provisional output

Candidate 57667fc in the private CT108 review-queue bundle connects opted-in Stage11 completion to the provisional publish drain. A retained unresolved claim with a successful continuation published an 837-cue optional Korean track, entered Jellyfin visibility pending, and reached visible on the next pass without rewriting the file. The original UNRESOLVED quality state persisted. A previously posted generated claim was also recognized idempotently. No production worker or timer was activated. Next: prepare approved scheduling and prove one eligible final replacement under the existing rollback policy.

## 2026-12-06 KST — Review track to final promotion gate

Candidate 7c29eb5 in the private CT108 final-promotion bundle adds a gate for a hash-approved final completion. Route a missing canonical track to the existing no-overwrite publisher and an already-published final to its existing hash-bound replacement workflow. Keep the optional review track until the correct final hash exists on NAS and the exact stream is verified in Jellyfin. The saved provisional sample is WAITING_FOR_FINAL. No final transition or production automation occurred.

## 2026-12-06 KST — Cache-aware operator review publication

Candidate 5ac41d1 in the private CT108 visibility bundle adds a single-title operator entry. It records the NAS receipt, waits up to 11 minutes for the exact file in Jellyfin's filesystem view, then verifies a selectable external Korean stream with no default or forced flag. A timeout is PENDING_JELLYFIN_VISIBILITY and retains the hash-bound sidecar for a later retry. The installed pilot pair was recognized through this entry without reinstallation or refresh; a missing-path check returned pending. No automatic production activation. Next review final-track promotion and rollback separately.

## 2026-12-06 KST — Cache-aware optional track pilot succeeded

The media container reads the same NAS library through an rclone mount with a 10-minute directory cache and polling disabled. The new sidecar was absent from the container immediately after NAS creation but later appeared with the expected hash. Only after this readback did the item refresh confirm a selectable external Korean SubRip review track, with both default and forced flags false. The existing canonical path was unchanged. No mount setting or service was changed. The private ledger records the 444-cue artifact and successful pilot. Next wire a bounded mount visibility wait into the operator workflow and exercise final promotion/rollback separately.

## 2026-12-06 KST — First optional review track pilot

Candidate 82de23f is in the private CT108 track-rollback bundle. NAS creation of a single optional subtitle succeeded. Jellyfin did not recognize the exact external stream after item refresh. Hash-bound rollback removed only the pilot file and its absence was verified. Next inspect actual container mount visibility and scanner behavior before another write; use the existing subtitle pair and private ledger. Wider publication stays pending.

## 2026-12-06 KST — Optional provisional subtitle track

Approved pilot policy separates optional Korean review-track publication from final eligibility. Candidate a3b5d84 is in the private CT108 operator-handoff review-track bundle. Local preparation and the no-overwrite script passed with a saved 444-cue pair. Existing final subtitles remain separate. Next: a one-title operator entry, exact rollback, and a live Jellyfin track check before wider use. No NAS/Jellyfin writes occurred.

## 2026-12-06 KST — Private acceptance assessment and operating pilot gate

Acceptance for a limited pilot: paired SRTs must parse, preserve exact cue identity and timing, and show no overlaps. At material uncertainty and ordinary dialogue samples, require understandable flow and no known or unresolved plausible omission, wrong meaning or playback sync problem that affects understanding. Minor uncertainty alone does not block. If material audio or timing evidence is missing, keep the title review-only. Sampling is not a full-title quality guarantee.

The existing private sample remains review-only. It passed paired structure, but one context-critical proper-name conflict remains in its actual Korean SRT, and absolute playback sync was not established from text alone. No title rerun or subtitle modification. See the private NEXT.md for source clues.

Next: prepare a one-title operational integration candidate using the existing queue, worker selection, title hold behavior, and Stage12 eligibility guard. Use a clean or separately validated sample for an actual publication pilot. First document rollback and confirm a provisional result cannot be published. Obtain approval before production activation or external writes; keep the current sample private.

## 2026-12-06 KST — Explicit audio dispute handling

Candidate a376112 is available in the CT108 private operator-handoff dispute bundle. Review receives the translation-request marker and must address the actual wording conflict. KEEP on a flagged cue is retained as AMBIGUOUS, preserving the original text and timing. Saved-response replay confirmed this behavior without new inference. Next: agree what material unresolved dialogue blocks everyday use, then prepare a separately authorized pilot for production integration and Stage12; avoid repeating broad isolated trials without an observed defect.

## 2026-12-06 KST — Live scoped review result

Candidate d1f1d37 is available in the CT108 private operator-handoff review bundle. A single live review accepted the source-linked translation-requested audio evidence and returned KEEP while citing unresolved alignment. It did not address the competing wording. Original subtitle hashes matched. Next: ensure a disputed term is explicitly adjudicated or remains AMBIGUOUS before claiming semantic acceptance.

# Teddy Downloader / missav-dlp-web — CURRENT HANDOFF

## 2026-12-06 KST — Stage11 operator handoff (S11-MVP001)

**IN_PROGRESS. The candidate produced private paired JA/KO SRTs and demonstrated that a held title does not block the next title. Production activation and semantic-quality acceptance are pending.**

- Pinned candidate commit: `b483ebcb56066626f03ecc2abaf76644c0ef175f`. The operator can retrieve its complete Git history and private sample manifest on CT108 under `operator-handoff/` in the existing Stage11 deployment directory. Open `NEXT.md` there and fetch the `codex-cli-transition` ref from the named Git bundle into an isolated checkout. The canonical branch contains this handoff; the private candidate and its newer contract are awaiting integration review.
- Implemented in the candidate: Codex CLI inline review, bounded split and resume for review batches, safe VM122 GPU status classification, and source-linked late audio evidence for flagged cues. Isolated automatic queue transition and exact private continuation both produced paired SRTs. The latest saved-evidence check confirmed source binding, target-only projection, and timing-free review JSON. It did not run the model or write subtitle files.
- Next: follow the private manifest for one retained audio sample. Reuse the baseline, translation and saved audio. Send the scoped review input through the existing Codex CLI review validator with explicit authorization for new inference. Confirm evidence reaches only the target cue, require paired JA/KO repair or an explicit unresolved decision, and compare original cue IDs and timestamps. Preserve the original SRT pair. Stop after this one review and report the result. No Stage12, NAS, Jellyfin, or production change.

## 2026-11-30 KST — archived V2 outcomes through the isolated durable queue

- **S11_V2_ARCHIVED_SHADOW=PASS.** A single operator-approved, nonpublishing CT108 run used the real selector, claim sequence, title locks and SQLite transitions exclusively against a disposable isolated queue. BLOR-289's bound prior `HOLD` (49/843 unresolved) persisted as `UNRESOLVED`, with no output. The same loop automatically selected DROP-141 next.
- DROP-141's retained private V2 output verified all four proof-bound artifact hashes and stored input bindings; the 168 Japanese/Korean cue timings matched and did not overlap. The isolated `GENERATED` state represents the verified existing result, **not** new generation. All 18 archived inputs matched before and after. No title-specific processing exception or additional retries were used.
- No production queue read/write, new model/ASR/media use, subtitle replacement, NAS/Jellyfin publication or production configuration change. The normal service remains inactive and timer disabled. This is archived-evidence scheduling proof; V2 production entry binding and a new live title run remain unverified. Preserve the existing queue and subtitle files.

## 2026-11-30 KST — fail-closed isolated V2 scheduler fixture

- **S11_V2_ISOLATED_SCHEDULING=PASS (synthetic fixture only).** A scratch-only scheduling entry is disabled unless explicitly selected, rejects missing opt-in and non-scratch `/opt` output before opening the database, enforces fixture-only inputs and queue membership, and rejects same-run replay. No publisher or legacy fallback dependency is wired.
- The fixture exercised the real private V2 generation entry and durable queue with synthetic inputs, with network/subprocess and out-of-scratch mutation denied. The first HOLD persisted as `UNRESOLVED` without artifacts; the next title was automatically selected and reached `GENERATED` without publishing.
- **Operating V2 binding remains INCOMPLETE.** No application code, service, timer, subtitle, production queue or NAS/Jellyfin state was changed. Keep the existing queue intact. The next decision is whether to add a separate, nonpublishing shadow run on its own queue before any production switch. Do not rerun the closed BLOR item or enable legacy fallback.

## 2026-11-30 KST — isolated durable queue HOLD-to-next verification

- **CANDIDATE_HOLD_TO_NEXT=PASS (isolated integration only).** On CT108, an isolated two-title harness used the private Codex-only V2 `generate_queued_title` entry, real pending selection, title locks, durable SQLite state store and real generation orchestration. All model and ASR inputs were synthetic; no network, subprocess, publication or out-of-scratch writes were allowed.
- The first synthetic title returned a strict source HOLD, persisted as terminal `UNRESOLVED`, with no subtitle bundle. Without any override or operator action between titles, the same harness selected the next eligible item and completed the five fixture phases to durable `GENERATED`. No pending items or publication attempts remained.
- **STAGE12_BATCH_SMOKE=PASS (separate canonical path).** The canonical Stage12BatchRunner continued after terminal non-MP4 and unresolved-no-speech results, completed the following item, and did not publish failures in scratch.
- **PRODUCTION V2 BINDING=INCOMPLETE.** The isolated harness supplied the multi-title loop. The installed normal scheduled runner is still the legacy `NativeNormalFirstPass` path, and the Stage11 normal timer/service are inactive (timer disabled). These are not a full production queue or real-media V2 pass. Before requesting deployment approval, validate the candidate through an isolated fail-closed V2 entry/scheduling integration, with no publication route and no legacy fallback.
- No real title was rerun, no external model/audio calls were made, and no existing subtitle, NAS/Jellyfin state, production queue or service was changed. BLOR bounded HOLD is preserved.

### 2026-11-30 KST — finite recheck boundary and BLOR legacy coverage

- Teddy confirmed: omit unsupported lines after bounded verification rather than repeatedly running the same evidence. Isolated minor omissions must not block completion; for concentrated uncertainty hold only the affected title, preserve existing subtitles and continue the queue. Revisit only when materially different evidence is available and likely to change scene comprehension, never because a run remains uncertain.
- Offline receipt-only audit reused all 140 verified receipts with new call budget zero. Existing KO provides no timing coverage over the two longest uncertain intervals (26.000 s at 00:15:12.688 and 11.840 s at 01:30:00.840). Two of the six longest intervals were fully covered by existing KO. Timing differences do not prove speech presence or content. No new evidence was introduced, no ASR or Codex ran, and existing SRT, publication and production remain unchanged. Prioritize at most the first two windows if independently justified new evidence becomes available; otherwise leave this title closed on existing subtitles.

### 2026-11-30 KST — BLOR targeted readjudication and queue isolation

- Under the approved Japanese-text-only boundary, a private replay reused 133 verified receipts and the 13 retained local audio-evidence windows. Native targeted readjudication used seven verified Codex requests of at most two groups each; first envelope 9,007 bytes, total run 141.88 s. No audio, media or existing Korean subtitle sent. Local preflight initially refused an unresolved runner path before any call; pinned runner resolution preserved the request identity. Three historical ambiguous transport entries were untouched.
- Terminal HOLD: 49 of 843 source groups unresolved, clustered into 43 spans, largest 26 s. Required evidence missing and unmapped counts were both zero. Concentrated-span criteria kept the hold. No new SRT and no conclusion about actual scene comprehension. Existing subtitle and production remain unchanged; ineligible for publication.
- Read-only five-title dispatch replay consumed this exact terminal result and visited all five, including all three titles after BLOR; it preserved BLOR as unverified without blocking other titles. No new inference or production queue test. Do not rerun the same evidence or add a title-specific exception.

### 2026-11-30 17:39 KST | DROP exact-window speaker-aware Korean smoke

- One operator-approved pinned CT108 Codex request completed (19 fully contained JA cues, anonymous speaker hints and same-window JA context only, 7,402-byte fixed prompt). The initial local envelope was refused before runner invocation because its timeout was not the pinned 180 s; repaired that client-only field without changing prompt/schema digest. Only the corrected run reached the model; no retry or additional evidence transfer.
- Private Korean SRT validated exact row coverage, order, existing cue times and round trip, no imposed labels. Four adjacent evidence changes remained separate cues. Zero internal Korean newlines and zero source cues with multiple admitted same-cue labels; this run does not show same-cue break placement quality. One unresolved audio flag remains a hypothesis; no further audio processing. No existing subtitle change or publication.

### 2026-11-30 17:34 KST | Offline Korean subtitle line-break regression

- Four focused offline tests passed in the isolated candidate (anonymous contextual labels, weak overlap as UNKNOWN, newline grammar, paired SRT rendering). A model stub's valid internal Korean line break survived primary translation parsing, coherence and final SRT serialization; malformed empty/extra lines were rejected. No fresh model, media, transmission or SRT replacement.
- This proves the software can preserve a supported newline, not that a real speaker-aware model will insert the correct line break. Actual Korean rendering quality and operational release remain unverified.

### 2026-11-30 17:25 KST | DROP exact-window speaker hints at translation input

- Starting from the previously approved 60 s internal speaker receipt, validated the existing JA master unchanged and exercised the real candidate primary request builder locally with a zero-call budget and transport hard-stop. Prior private run replayed 53 verified receipts only. No new ASR, media decode, or external/model transmission.
- All 169 primary cue rows assembled. 17 had admitted anonymous current-speaker hints and 27 had one or more neighboring speaker hints; compared exact before/after alignment and never invented an individual label. One of 18 JA timing-linked cues did not pass normal transport admission. The staged input is not a translated result. Actual output line breaks, speaker accuracy, and deploy readiness remain unverified.

### 2026-11-30 17:21 KST | DROP-141 exact 60 s speaker-link diagnostic

- Operator approved only 00:45–01:45. One existing internal VM122 GPU pyannote request completed in 63.03 s including source preparation; decoded interval and PCM receipt digest/source binding matched, temp media was cleaned, original source/KO hashes and Stage12 state unchanged. The model returned 16 standard turns and two anonymous clusters, not verified speaker identities or accuracy.
- Replayed 53 saved Codex receipts with zero fresh external requests. Validated the original JA master byte-for-byte, then in a separate in-memory diagnostic used the native source/group and JA materialization functions with newly attached speaker evidence. Of 169 JA master cues, 18 carried traceable time-overlapping speaker links; 150 entirely outside the window remained UNKNOWN; no text, cue ID, source ownership, order, or timing changed. This projection is not a new speaker-aware Codex receipt and was not exported to a working subtitle.
- Replayed JA/KO SRTs byte-identical to previously verified DROP private outputs. End-to-end speaker-aware KO line formatting, human speaker-quality ground truth, full-title or five-title behavior, and rollout remain unverified. No follow-up model/audio run, external transport, existing subtitle write, or publication.

### 2026-11-30 17:16 KST | Speaker-evidence gate: five-title checkpoint audit

- Three prior outputs are provisional: BAGR and DROP technically verified under the current work; HSODA has a prior paired candidate with a mixed/borderline meaning sample. BLOR is pending a scoped resumption from cached evidence; DOKI's unverified singleton must not be blindly repeated. No five-title deployment claim.
- All five saved baselines lacked standalone speaker evidence in the selected artifact directory. The actual BAGR/DROP continuation constructs the review plan without a speaker provider; their privately verified Japanese masters contain 279/169 UNKNOWN cues respectively and zero attached speaker evidence. This is not proof that the deployment path is broken, and it is not a speaker-quality PASS.
- Separate offline-only speaker tests passed (utterance/source timing/UNKNOWN smoke; six coverage and batch tests using the installed STT interpreter and simulated worker). Source binding and bounded GPU support exist in the isolated candidate. Measured offline plans would touch 44 BAGR or 53 DROP windows if run whole; no new model/audio action or transmission was performed. Start with a separately approved bounded local window to verify timestamps and reference propagation rather than claiming quality or restarting both titles.

### 2026-11-30 17:07 KST | BAGR legacy-only timing breakdown (offline)

- Using unchanged legacy and verified private KO, computed 23 old-only intervals across 19 clusters (2 s join rule), 47.26 s net length. The largest single interval, cluster net, and total in any rolling 60 s period were each 5.96 s. No observed time concentration in this comparison.
- 43.36 s overlap source intervals intentionally withheld as unresolved. Outside those flags, 3.90 s in five pieces overlap baseline ASR; 2.88 s are in the JA Master and trace to three final-review OMIT/SOURCE_NOISE dispositions, and 1.02 s do not overlap JA Master. These statuses are review evidence only, not proof of true silence or full comprehension. No repeat audio, external call, existing SRT write, or publication. Comparison not used to promote unsupported speech.

### 2026-11-30 17:00 KST | BAGR late uncertainty timing cross-check

- All six late translation audio-review flags were fully covered by the timings of both the legacy and new KO files (zero candidate-uncovered seconds over these flagged intervals). This establishes no gap at those times, not correctness of the dialogue. No repeat audio, publication, or write to the source or existing subtitle. Further comparison should prioritize actual timeline differences rather than repeat these same intervals.

### 2026-11-30 16:57 KST | BAGR-093 bounded omission private candidate verified

- After the first deliberate 48-new-request slice stopped with all 48 new receipts verified, a dry replay re-used 96 verified receipts and re-bound the exact next previously unsent request. Resumed slice reused 96 and verified one new request; final status PRIVATE_READY, no new ASR or broader source scope.
- Independent proof check: 276 JA and 276 KO cues with identical paired timing and zero overlaps; four bound artifact hashes and unchanged baseline/existing KO verified. All 26 unresolved source keys (including one isolated invalid oversized output) were excluded from the JA Master and retained in the private uncertainty audit only. Six late audio flags remained recorded; not a claim of confirmed missing speech or a request to repeat ASR.
- Existing KO had 298 cues; 272 exact intervals matched; 47.26 seconds legacy-only, 13.66 seconds candidate-only. Timing consistency PASS; semantic/speaker/source coverage quality not established from these facts. No replacement or Stage12 publication. DROP unchanged on replay, other titles not re-run in this checkpoint.

### 2026-11-30 16:42 KST | Common bounded-uncertainty candidate, private trials only

- Operator approved moving on after bounded uncertainty checks by omitting unsupported dialogue, not promoting it. An isolated long span and global ratio are warnings; multiple source groups concentrated within the existing joined-span limit, missing required evidence, or detached timing/coverage still stop private output. This does not prove scene comprehension or authorize Stage12. No title exception, new ASR, or operating change.
- Candidate dry replay reused 48 BAGR-093 receipts, passed the source gate and generated a bound, 7,154-byte translation request from the prior approved source scope only. The extra diagnostic transcript was not loaded or sent. A separate 8,473-character malformed generated JA output hit the existing field limit; isolate it and its connected source ownership from the private candidate without truncating or rewriting dialogue. Audit retained; 26/308 unresolved groups after isolation, largest multi-group span 5.96 s, no unmapped or missing required recheck. Ten policy cases, including concentration and isolation, plus connected ownership checks passed.
- DROP-141 replay reused 53 verified receipts without model/media calls: both private SRT files byte-identical to its prior candidate. Other titles not re-run in this checkpoint. BAGR live candidate verification is in progress. Existing subtitles, production, and publication remain untouched.

### 2026-11-30 16:34 KST | BAGR-093 single-window local verification

- Exact operator-approved diagnostic: one 7.180-second window outside the prior three approved windows. The native offline replay re-used 48 receipts and reproduced the common long-span hold before translation. One bounded request to the existing internal GPU Whisper worker completed, 4096 MiB floor preserved, worker/tunnel and temporary media cleanup verified. No external text/audio call.
- The model returned two nonempty Japanese-script hypotheses, both inside the exact approved interval. Neither matched the one bound prior ASR segment; they did not match after concatenation and normalization either. These are unverified, conflicting hypotheses, not proof of spoken dialogue or a recovered omission. No insertion, policy exception, or repeat request. BAGR remains held before translation; existing subtitle/source unchanged. No production, NAS, or Jellyfin changes or publication.

### 2026-11-30 KST — BAGR-093 native source gate hold, narrowed to one unverified gap

- Approved BAGR-only native run reused 47 receipts, completed one new transport-verified targeted readjudication from the three saved local evidence windows, and ended 16:20:01 KST. No translation or SRT output, no new audio, production or publication. Original hashes guarded.
- Scope-preserving offline replay reused all 48 receipts and verified exactly one blocking long uncertain source interval, 7.180 s against the common 6 s guard; ratio warning is nonblocking. 25/308 groups unresolved; zero missed required prior evidence, unmapped groups or excessive cluster threshold. The 7.180 s span is completely outside prior saved audio windows and wholly unrepresented by existing Korean timing. This is a gap candidate, not proof of audible dialogue or missed meaning.
- Do not lower the gate for a title or repeat the same textual adjudication. Next proposed step is exactly one protected local-only audio recheck of that span, subject to explicit user approval. No other title or production deployment implied.

### 2026-11-30 KST — DROP-141 saved checkpoint reaches private JA/KO SRT

- Approved isolated Codex-only continuation from baseline Japanese ASR and the two saved local targeted windows. Initial run completed native re-adjudication and two translation parts; one 32-cue transport shard had no verified receipt and was not resent. Ordered 16+16 children completed the third part. The first final review was blocked before send by the local prompt limit; deterministic target chunking keeps neighboring context and native validators.
- Final continuation 16:12:32–16:14:02 KST; replayed 48 verified responses, added 5 verified requests. Independent readback passed exact Codex settings, all four output hashes, original ASR/legacy SRT hashes, Japanese–Korean timing parity, and no overlap. Each candidate SRT has 168 cues, old Korean 173; 167 timings match exactly; old-only total 12.560 s (longest 4.180 s), candidate-only 2.100 s.
- Trial remains provisional: 7 preserved source uncertainties and 4 post-translation audio requests. Full semantic quality, timing versus original audio, speaker accuracy and integrated production readiness are not proven. No new ASR/media access or operational writes and Stage12_publish_eligible remains false. Preserve original subtitles.

### 2026-11-30 KST — true saved-evidence resume rehearsed without external calls

- Ran the unchanged private V2 stages against isolated copies of the three checkpoint databases and exact saved targeted artifact/linkage pairs, with fresh transport and all new audio forbidden. Preserved originals and existing subtitles. Reused BAGR 47, BLOR 133 and DROP 26 verified receipts (206 total); all reached their first fresh targeted language judgment with no audio replay.
- First-request private envelopes: DROP 11,070 bytes, BAGR 14,237 bytes, BLOR 39,789 bytes. Do not send BLOR's large envelope as-is after the earlier timeout history. Start with DROP as a narrow end-to-end continuation pilot after authorization, then bound any further requests; preserve validator and uncertainty handling.
- No fresh requests, subtitles, production change or publication. Separate prior three-window comparison is not a native pipeline decision and must not be injected as one.

### 2026-11-30 KST — common rule in five-title dispatch replay

- Reused the isolated five-title dispatch loop with a saved-receipt job callback and common meaning disposition. Visited 5/5, including all four following BAGR-093's review marker. BAGR queued for review in the replay result only; BLOR preserved as unverified; DROP kept; HSODA and DOKI not compared in this phase. Existing title states and hold reasons unchanged. Missing comparison is not a PASS.
- Replay only: reused terminal snapshots and validated comparison result, sent zero requests, did not rerun titles, and did not change the live queue, services, subtitle files, publish eligibility, or deployment. This proves dispatcher behavior with the saved callback, not live queue integration or five complete SRTs.
- Before production consideration, validate a real isolated continuation with approved scope and usable outputs; no live publish or production move until separately approved.

### 2026-11-30 KST — common conservative subtitle follow-up rule validated offline

- Teddy approved the same rule for every title. For a validated meaning comparison, ALREADY_CONVEYED keeps the subtitle even if a timing gap exists; UNCERTAIN, unknown or missing evidence preserves the existing subtitle and never invents dialogue; POSSIBLE_MEANING_GAP creates a review candidate, not an automatic insertion or a confirmed omission. No disposition from this shadow rule blocks an unrelated work or authorizes publication.
- Pure-function shadow replay passed all three actual saved comparison receipts and missing/unknown evidence cases: DROP-141 KEEP_EXISTING, BLOR-289 PRESERVE_UNVERIFIED, BAGR-093 QUEUE_MEANING_REVIEW. Labels only; no new model calls or data transfer. This tests the routing rule, not correctness of the underlying speech, completeness of the works, or an integrated queue.
- No title-specific production logic, no SRT replacement, and no runtime, queue, NAS, Jellyfin or deployment change. BAGR remains a review candidate rather than a confirmed edit. Next integration should reuse the existing isolated checkpoint/queue interfaces and preserve Stage12 ineligibility until separately authorized.

### 2026-11-30 KST — three-window scoped text cross-check complete

- Approved pinned Codex text-only request exited 0 at 15:16:16 KST. Three anonymous windows, one each from BAGR-093, BLOR-289 and DROP-141; only contained existing Japanese ASR, contained legacy Korean cues, and corresponding local recheck text. No audio, media, timing, paths, identity, or adjacent context were sent. Input hashes unchanged.
- BAGR-093: POSSIBLE_MEANING_GAP. BLOR-289: UNCERTAIN. DROP-141: ALREADY_CONVEYED in supplied text despite timing gap. These are limited comparisons of competing ASR and existing subtitle text, not audio truth or full scene quality.
- Do not fill DROP from timing alone or invent content for BLOR. BAGR is the strongest remaining meaning candidate, but no approved correction or replacement. No new SRT, production changes, publication, or Stage12 eligibility. HSODA remains provisional, DOKI remains held.

### 2026-11-30 KST — BAGR-093 legacy gap trace

- The preserved, hash-matched legacy Korean SRT came from ASR_ONLY. The controller reports 294 KEEP, 10 OMIT and 4 REQUIRE_SECOND_EVIDENCE baseline decisions only as title-level counts. External Japanese validation failed and alignment was not attempted.
- The candidate with the long Korean timing gap binds to one source. That source is not among the four previously targeted sources, and no old targeted window overlaps this candidate window. No per-cue reason is available in these artifacts; aggregate OMIT counts cannot prove deliberate omission here. Current V2 saved receipts are source-adjudication replies, not translation or final-quality receipts; no BAGR V2 SRT exists.
- Keep this as a distinct legacy translation/coverage candidate rather than incorrectly asserting an ASR miss or a deliberate omission. No new processing or production changes.

### 2026-11-30 KST — Stage11: local comparison of the 12 scene-relevance candidates

- Read-only comparison checked exact preserved ASR/legacy Korean subtitle hashes, rechecked stored second evidence, and used no external requests or new media processing. All 12 candidate windows intersect old Korean cues; none is wholly absent. None has exact normalized Japanese agreement with the overlapping baseline ASR (not a semantic difference or an accuracy score).
- With a 250 ms tolerance on both sides of existing ASR/Korean cues, six windows have continuous existing Korean timing coverage over all candidate speech spans and six have partial timing gaps. Two contain a contiguous span of at least 1 s absent from BOTH baseline ASR and Korean timing: BLOR-289 one (1.630 s) and DROP-141 one (3.760 s). BAGR-093 has a long Korean-only timing gap while mostly covered by baseline ASR (longest joint gap 0.336 s).
- Prioritize the two joint timing-gap candidates and trace the BAGR translation/omission decision separately using saved receipts. Timing and isolated text relevance do not prove that any spoken line was missed. No SRT, original, deployment, or publication changes.

### 2026-11-30 KST — Stage11: bounded second-evidence text triage completed

- One approved pinned CT108 Codex request completed 15:02:13 KST (exit 0); exact 18 anonymous window results and six evidence file hashes validated. Only new transcript strings were sent, no raw audio, video, title IDs, source paths, timings or legacy subtitles.
- BAGR-093: 2 scene-relevant, 1 low-value; BLOR-289: 9 scene-relevant, 3 low-value, 1 uncertain; DROP-141: 1 scene-relevant, 1 low-value. Overall 12 candidates, 5 low-value, 1 uncertain. Text-only relevance is not proof of accurate speech or source correction; never derive an approved correction solely from these labels.
- Retain the five baseline results unchanged. HSODA-104 still provisional; DOKI-037 still held. No fresh SRT or publication, no production changes. Recommended review next: local evidence comparison for the 12 scene-relevant windows, then a common rule for conservative candidate treatment, with actual quality and deployment separate.

### 2026-11-30 KST — five-title pilot: approved local audio phase complete; translation still on hold

- Bounded local Whisper recheck completed from 14:34:20 to 14:38:58 KST, BAGR-093 3/3, BLOR-289 13/13, DROP-141 2/2. All 18 result IDs and bindings match their saved plans and V2D linkages, and no staged media files remain. Each result is PRESENT_UNRESOLVED: second evidence exists, not a language decision or transcript quality pass.
- Reused 206 existing Codex receipts; fresh Codex calls 0. SHARED_CODEX_PREFLIGHT_UNAVAILABLE at the next checkpoint reflects the intentional local-only guard, not a proven provider failure. No new media or derived text left the locally approved audio path; no fresh SRT, production change, or Stage12 eligibility.
- HSODA-104 remains provisional (meaning sample: 1 adequate, 2 borderline); DOKI-037 remains held at a timed-out singleton. Do not retry the 18 audio windows or that singleton blindly. Retain original inputs and old subtitles. Next candidate step is a strictly bounded continuation from saved evidence, with separate approval before transmitting newly derived text. Full cold-run and subtitle/speaker quality remain unverified.

### 2026-11-30 14:31 KST — bounded bilingual text quality sample

A separate single-call Codex-only review of three chronological windows (8 aligned subtitle cues each; 24 total) returned 1 adequate and 2 borderline for private-viewing comprehension, with meaning concerns in the borderline windows. No rewrite was made. Only hash-verified paired Japanese/Korean subtitle text was used, without original audio, new ASR or legacy track transmission. The model evidence is a sample, not a whole-work meaning, speaker, or release pass. The remaining 18 targeted local audio windows need owner approval; no production update or publication.

### 2026-11-30 14:11 KST — bounded five-work checkpoint closeout

The exact-response recovery isolated work-local stops and reused all verified receipts. The first cycle finished with all five visited; the second and final narrowly scoped continuation brought three of four transport holds to the mandatory targeted audio-evidence gate. Read-only replay with verified receipt hashes proved these are 3, 13 and 2 local windows (18 total); no source audio/video was opened, replayed or transmitted. One title has a durable ambiguous singleton compact-source attempt; retain receipts and do not resubmit the same request. One earlier provisional paired output remains independently verified: 256 equal JA/KO timing intervals, 256 exact prior timing matches, 9 missing legacy ranges, no overlap, longest gap 2.9 s. Integrity/timing pass is not a semantic, speaker, audio, or release pass. No production writes, publishing, software release, or new scope. Continue only within approved read-only comparison; targeted local audio needs separate approval.

### 2026-11-30 13:21 KST — five-work isolated continuation (in progress)

All five jobs were visited in the same common run; a work-local failure did not block the following works. One paired provisional JA/KO output exists and was independently verified offline without repeating the model work: four artifact hashes and source/old-track hashes match, 256 of 265 legacy timing intervals are exact matches, with no overlaps or new timed intervals. The runner's post-output bookkeeping incorrectly treated the Codex provenance mapping as a Boolean; the separate verifier now checks exact provenance settings and the private/non-publishable flags. Missing legacy intervals total 15.22 s; longest single interval 2.9 s. This is an integrity/timing result, not a meaning or speaker pass. Three work-local unverified receipts are held; one service timeout was directly confirmed in the host journal. The longest work resumed from its prior slice automatically. No production change, publication, raw-audio replay, new scope, or release approval.

## 2026-11-30 Stage11 common recovery + five-title continuation in progress

- Personal viewing acceptance: preserve the material dialogue and scene meaning. Commercial translation polish is not a release gate; demonstrably unsupported speech or speaker assignments must not be invented. Keep deterministic timing, identity and private-output safety checks.
- Apply common rules to all five works. Exact-match old receipts remain reusable; an unconfirmed original compact-source request is quarantined and may be replaced by bounded, strictly smaller, separately bound batches, not blindly reissued. A verified completed response rejected by an allowlisted compact-source validator may get one separately bound retry with an exact token in its schema. Never weaken the local validator or treat an unconfirmed request as a received-invalid response.
- 21 relevant unit tests and an offline entry-point run passed. The integration run replayed prior responses and demonstrated separate child requests for both ambiguous cases, an exact-token retry for the received-invalid case, and continuation to the next fresh request for the other two. No new inference during that test.
- Actual isolated continuation started at 12:44:04 KST on prior ASR/checkpoints through existing text-only Codex route; full completion and quality are pending. The earlier two newly validated responses were carried forward. No audio ingest, legacy SRT rewrite, operation change, or publication. Deployment remains HOLD.

## 2026-11-30 Stage11 V2 shared-stop isolation, bounded live candidate

- The private pilot no longer infers shared failure by counting unverified title-local requests. A no-inference runtime preflight guards only the first fresh reservation per slice; if it fails, block new requests without disabling exact saved-response reuse. Existing ambiguous attempts remain quarantined. Two entry-point integration scenarios verified 176 replays each; 17 checkpoint/comparator/compact source unit tests passed.
- 12:37:23-12:38:22 KST, exit 0. Ran the previously authorized text-only CT108 Codex route on original checkpoint copies, with at most one fresh request for each of the two resumable checkpoints. After two ambiguous attempts stayed quarantined and the received-invalid batch failed validation, the two remaining jobs resumed automatically: 12 and 64 previous responses reused respectively; one fresh response each verified and accepted before the intentional next checkpoint. All 178 prior journal rows preserved; 176 old verified responses reused and two new verified rows created. Existing ASR/KO hashes checked; no new AV, no production changes or publication.
- This passes bounded live queue isolation and checkpoint advancement. It does not pass finished-subtitle quality, full-title completion, or the one-time retry path for a received-invalid result. Keep deployment on HOLD. Next: wire and verify one proof-bound retry for a received-invalid compact JA batch without changing prior receipt identities, then continue the eligible checkpoints without restarting the five-title pilot.

## 2026-11-30 Stage11 V2 offline checkpoint recovery verification

- Ran the exact pipeline entry point with isolated SQLite copies, original request bindings, and a zero-new-call budget. All 176 saved transport responses replayed, with zero model or audio calls. Original stores and ASR/legacy subtitle hashes were unchanged. No new subtitle output or publication.
- Tested ambiguous cases first: 38 and 40 verified responses replayed, then each stopped at its original unverified attempt without calling the provider. The independent invalid response reproduced its semantic validation hold after 22 responses. Even after those cases, the two healthy checkpoints replayed 12 and 64 responses and stopped exactly at the first uncached request. The latter stop was intentional and confirms the resume boundary, not completion of the next live request.
- The isolated strict request-schema candidate binds the exact compact JA token without weakening response identity validation. Ten compact-source unit tests passed. Schema changes alter request identity: do not relabel previous receipts; use original request identities for replay. Live schema enforcement, bounded rejected-batch retry, integrated shared circuit-breaker correction, and live end-to-end resume remain unverified. No deployment.

## 2026-11-30 Stage11 V2 isolated five-title pilot

- 11:06:50-12:07:12 KST, 3,621 seconds elapsed. All five started, none produced paired SRT. Harness exit 0 means scheduling concluded, not a quality pass. Prior ASR and legacy Korean subtitle hashes matched; no new audio/speaker pass, no publication, and no production queue changes.
- Queue isolation PASS: after distinct per-title holds the loop started the next work. Two titles checkpointed after 12 and 64 new calls; the second pass was skipped by the shared breaker after two unverified transport attempts. Live checkpoint resume INCOMPLETE, zero reused calls. Totals: 178 call starts, 176 transport-verified responses (not necessarily semantically accepted), two ambiguous starts that must not be blindly reissued.
- One additional title was held for an exact JA batch binding mismatch: response had all eight groups, but an 18-character token instead of the exact 20-character request token. Offline replay reproduced the rejection from 22 verified transport receipts without new inference. The other two holds were missing verifiable transport receipts; the shared upstream cause was not demonstrated.
- Legacy comparison, timing/layout, content quality, and speaker quality INCOMPLETE; there is no output to compare. Production deployment remains HOLD. Preserve receipts and published subtitles. Next, classify transport failures before attributing systemic outage, and validate a generic batch-token/retry correction without weakening identity checks or rerunning successful calls.

### 2026-11-30 KST: second-title shared-rule shadow calibration (sample only)

- User authorized existing DASS-884 Japanese ASR text in the existing Codex path solely for isolated source adjudication. One bounded sample across 12 spaced source-group strata completed exit 0, 355.74s, 21/21 validated receipts, 144 of 1,872 groups. Full initial source would need 291 compact requests versus current ceiling 128. No new audio/video processing or transfer, speaker stage, translation, SRT, production change or publish eligibility. Holding and rollout unchanged.
- First-pass sample: 8/144 unresolved (5.56%), eight separate timed clusters, longest 3.600s, zero unmapped groups and zero flagged groups missing mandatory second evidence in this sample. No audio recheck was run. All tested 2%/3%/5% shadow limits held solely on ratio; 6s single and 10s cluster ceilings did not trigger. This is not a title-level quality or recall judgment.
- FNS-258's four spread-out locations continued with warning at 3%/5%; the DASS comparison shows a low hard ratio alone may again stall on scattered short uncertainty. Do not tune a pass threshold from two titles. Recommend separating an advisory ratio from hard holds for missing required evidence, concentrated/topically material gaps evidenced by the source, or independently supported broad coverage failures; before rollout also resolve the existing call limit on long dense inputs. No policy activation or title exception.

### 2026-11-30 KST: title-independent omission guard shadow evaluation (not enabled)

- Owner chose one shared review policy, no per-title exception. Ran an isolated deterministic metrics prototype; no ASR, Codex, external transfer, output SRT creation or publisher/queue activity. The existing guard still applies. Candidate metrics are unresolved-group fraction with exact denominator, longest timed unresolved source span and largest cluster span (join at <=2s), with hard holds when mandatory recheck evidence, timings or denominator are missing. Long source gaps missed entirely by ASR require separate speech/coverage evidence; this guard is not a recall or semantic-completeness metric.
- One fresh-held FNS-258 run reproduced the current hold using 37 exact bound source receipts and preserved internal targeted evidence: 4/144=2.78%, four separate clusters, longest span and largest cluster 2.740s, no missing required evidence. Using trial single/cluster ceilings 6s/10s, a 2% ceiling held and 3%/5% continued with warning. Three earlier same-title proofs bound their uncertainty ledgers and all 144 unique group IDs: each had 2/144, two clusters with a 2.580s maximum, and continued with warning in the 3% shadow. Same-title replications are not independent-title calibration.
- Ten synthetic controls passed: clean, isolated short gaps, sparse high ratio, dense concentrated gaps, long single interval, missing mandatory audio evidence, invalid time, absent coverage, exact boundaries, and separation across long silence. The trial numeric values are comparison settings, not production defaults. DASS-884 source-only evidence did not yield an equivalent full adjudication ledger; the archived SNOS-377 cold audit checked was incomplete. Cross-title calibration, output behavior and deployment remain unverified. Do not choose a threshold solely to pass this title. If second-title Codex text is needed, obtain its scope separately before running it.

### 2026-11-30 KST: FNS-258 source guard cause confirmed (read-only exact replay)

- Rebuilt the same source plan from the preserved 144-cue baseline and 356 anonymous speaker spans and revalidated all 37 cached Codex receipts against exact prompt/schema/settings. The one earlier targeted-audio record was reused. No new outside or internal model requests ran; neither the earlier artifacts nor production changed.
- The unchanged guard reproduced HOLD: four unresolved source groups out of 144 (four uncertain source members), exceeding the configured limit of two. Zero groups lacked required second-audio evidence. This is the count guard, not an inference or runtime crash, and it is not a measure of dialogue completeness or plot significance.
- No threshold, final subtitles or publishing changed. Proposed for owner review only: a single FNS-258 private completion replay at a cap of four, exact existing source/targeted receipts retained, skip unresolved source text without invention, unchanged targeted retry limits and continued fail-closed publication. General policy and one-title production pilot remain separately approval-gated.

### 2026-11-30 KST: FNS-258 final isolated readiness check (HOLD, not deployed)

- The first readiness wrapper selected system Python instead of the existing Stage11 virtualenv; its missing audio dependencies caused an exit 3 after 26.56 seconds with zero Codex or speaker calls. The same corrected completion launcher then ran with the existing Stage11 virtualenv, whose PyAV and NumPy imports were verified; no dependency or service was installed or changed.
- The corrected fresh run reached terminal HOLD / exit 2 at 10:30:51 KST (782.86 seconds). It completed 144 Whisper baseline cues and 23/23 anonymous speaker windows (356 spans), then recorded 37 Codex source calls and one targeted internal audio request. The source guard stopped the run before translation with PRIVATE_SOURCE_OMISSION_BOUND_EXCEEDED. No new subtitle pair was produced. The production guard and original preservation check passed; Stage12 publish eligibility stayed false.
- This guard has two independent predicates: the private limit of two unresolved source groups, and the requirement for second audio evidence when originally requested. The terminal receipt does not distinguish the two; do not infer more than two omissions from the reason code or conflate this with the two earlier sampled locations. Historical isolated subtitles and successful stage evidence remain intact. Do not repeat the entire title or relax the guard by default. Determine whether the preserved source receipts can distinguish the predicates without additional inference; any relaxation of the release criteria or production pilot needs separate express approval.

## 2026-11-30 KST | S11-MVP001 latest FNS-258 scene-delta verification

- Exact latest 141-pair vs prior internally checked 142-pair: identical baseline ASR and 356 anonymous turn spans; 140 final cue intervals shared and 139 shared Japanese renderings byte-identical. At 01:16.624–01:19.284 Japanese text changed without a timing change. Korean differs in wording in 85 shared slots; this is not a count of meaning errors. Three prior sparse intervals remain blank in both outputs, including the 65-minute known risk.
- Actual bounded new evidence in 51.99 s: two existing internal Whisper crops totaling 10 s around 05:53 and 06:14 plus one CT108 Codex text-only comparison with two additional retained controls. Both fresh audio samples suggested possible omissions, not a verified transcript, and did not reproduce a consistent speech/subtitle offset on the supported lines. The model judged selected current Korean meaning preserved in all four comparisons; for the two controls no fresh synchronization finding was made.
- Ledger trace: 05:53.176–05:54.356 was excluded as UNCERTAIN after the late acoustic branch; 06:13.820–06:15.960 was excluded as unresolved in source/master review. Neither is a timed cue dropped by Korean translation. At 05:54.816–05:56.716 the current pipeline retained a distinct existing baseline cue that the previous trial omitted. These checked changes were not a blanket retime.
- Two same-model hypotheses and sample-limited language judgment do not establish independent ground truth or exact recovered lines. No forced restoration or guessed dialogue; private files, production/NAS/Jellyfin and previous outputs verified unchanged. No full-title rerun or publication. Real recall/alignment and deployment remain HOLD/INCOMPLETE.

## 2026-11-30 KST | S11-MVP001 completion reporter regression passed

- Replayed only the original and corrected final status/readback blocks against the exact preserved real FNS-258 artifacts and a typed result reconstructed from the hash-verified proof counter. The original block reproduced the field AttributeError before recording success. The corrected block returned PRIVATE_READY, 141 matched cues per track, zero overlaps, one actual targeted request and one omitted late uncertainty.
- Model calls zero; the historical exit 3, original status and all output digests remained unchanged. Rechecked the same read-only NAS/Jellyfin/rollout and fallback boundaries. This proves the repaired completion block in a replay, not a new full-title run or a clean exit for the original launcher.
- Private technical completion now has a focused regression proof. Release readiness remains HOLD; scene-level recall, exact speech alignment and production admission are not inferred from paired timestamps or replay exit. No settings, publication or subtitle changes.

## 2026-11-30 KST | S11-MVP001 instrumented FNS-258 cold result and readback

- The private candidate generated a paired result in a single fresh run without checkpoints or human intervention. 1119.22 s to terminal reporting, 144 Whisper baseline cues, 23/23 GPU speaker windows (356 anonymous turn spans), three source-gap audit nominees, zero extra candidate-stage Whisper calls, 54 observed CT108 Codex CLI dispatches. No Hermes execution.
- Actual positive late acoustic branch PASS for this run: one 2.380-second window triggered after translation, one internal GPU check returned one hypothesis, and Codex marked it UNCERTAIN. The pair omitted that late cue rather than guessing it, in addition to two source-stage uncertainty groups. Hash-verified proof binds this specific verdict, Japanese Master and baseline.
- Paired artifact readback PASS: 141 Japanese and Korean cues, identical intervals, positive durations, no overlaps, one line per cue, two SRTs and complete expected proof set. Published or eligible: NO. Earlier fallback and production/NAS/Jellyfin unchanged; staging media cleaned.
- Outer test launcher status FAIL (exit 3) only after it had generated and structurally checked the verified pair: its final status reporter referenced nonexistent result field targeted_asr_requests rather than targeted_asr_requests_started. Reconfirmed with field inspection and independently revalidated immutable artifact hashes/timing without inference. Corrected field in a new isolated launcher copy, compile and exact reference checks passed. Original status and files remain preserved; no second whole-title rerun and no claim of a clean original wrapper exit. The former separate Codex failure was not reproduced but its historical cause is not known.
- Private one-shot generation and actual late guard behavior PASS; technical SRT timing structure PASS; wrapper original FAIL with isolated correction verified statically. Exact speech alignment, speaker identity/turn accuracy, dialogue recall and translation quality remain INCOMPLETE on bounded evidence. No promotion of provisional artifacts, no setting changes, and Stage12/production deployment remains HOLD.

## 2026-11-30 KST | S11-MVP001 instrumented FNS-258 cold validation started

- Owner authorized continued isolated validation until an operating decision is necessary. One fresh FNS-258 attempt started on the current isolated candidate `da091866d90232d2405862bca88d76ba11541542`, with new source capture, existing GPU Whisper and pyannote and CT108 Codex-only language phases. No checkpoints seeded into this cold run; earlier proven files remain frozen.
- Enabled the private final phase-stop diagnostic and existing guarded late-audio route. New source-gap discovery participates in audit-only mode here, with zero added targeted source-gap Whisper calls; actual two-call source-gap verification remains independently demonstrated on FNS-258 and DASS-884. This avoids spending the late acoustic budget twice and does not change any operating threshold. No authorized prerequisite expands.
- Preflight passed and fresh private GPU baseline phase began. Follow-up registered to check terminal result. Neither a cold completion nor an actual positive late-audio trigger is claimed yet. No publishing, NAS subtitle, Jellyfin, production worker/timer or queue modifications.

## 2026-11-30 KST | S11-MVP001 dialogue-dense second-title source cross-check

- Owner authorized one additional dialogue-rich selection under the same source-only budget. DASS-884 had the highest historic timed-ASR coverage among the eligible saved canary samples reviewed (1872 segments, 43.6% uni…232152 tokens truncated…ly unseen synthetic quality check

- User approved a two-fixture check (one Codex exec each). Parent wording in `2e4c39ba08341e2369e61c98519eed8a29207ddd`; measured tools-off baseline in `d0f71a9ad23d9b45cd9c95e6823da04b24e57508`. Actual CT108, official CLI 0.172.0, requested gpt-6-luna/medium, existing auth and account, unchanged restrictive filesystem/network setup, read-only sandbox, 30-second cap per run. Separate one-shot reservations, no retry/fallback. Effective model/effort/provider request count not independently exposed; no new Hermes/SIWC inference.
- Used the exact `ja-ko-v1` block, original JSON instruction and schema, tools-off settings and identical retained Japanese input. Unseen test uses a newly authored museum conversation with no references in the model input. The unseen run has no measured old-prompt baseline and is a coverage check, not a causal comparison.
- Retained: exit 0, one completed turn, **18.398 s**, first observed model item 18.129 s, **10,817 input / 556 output / 11,373 sum**. Versus measured tools-off baseline: +125 input tokens and +5.208 s in this one sample; not evidence of a stable slowdown. Recovered cue 27's “more,” cue 13's timing intent, and cue 6's emphasis. Cue 14's debt/respect idiom still reads like shame; cue 15's “과장이세요” is awkward and ambiguous; cue 1 still adds a speech event not stated in the original.
- Unseen: exit 0, one completed turn, **21.060 s**, first observed model item 20.804 s, **10,923 input / 689 output / 11,612 sum**. Conditions, amounts, negation and uncertainty generally preserved (e.g., 5–9, 13–15 and 19–20). Cue 25 `猫の手も借りたい` is rendered literally instead of “오늘은 손이 모자라서 누구라도 도와주면 좋을 정도야”; cue 16 overstates a mild apology and cue 21 narrows “getting ahead of oneself” to notifying early, plausible in context.
- Both: 30/30 ordered integer IDs and strict JSON, zero cached input/cache writes/reasoning output, no timeout, malformed events, unexpected tools or residual isolated-UID processes. No missing cues; local meaning drift remains. Treat as mixed quality, not an overall win or production approval. No product code or runtime config changes, no deployment, no SIWC activation or CT120/121/V2-E changes.

### Retained fixture

| Cue | Japanese | Prior tools-off Korean | v1 Korean |
| ---: | --- | --- | --- |
| 1 | 先輩、昨日の件なんですけど。 | 선배, 어제 말씀드린 건인데요. | 선배, 어제 말씀드린 건 말인데요. |
| 2 | ああ、例の資料？ | 아, 그 자료 말이야? | 아, 그 자료 말이야? |
| 3 | はい。部長にはもうお渡ししましたか？ | 네. 부장님께는 벌써 드렸어요? | 네. 부장님께는 벌써 전달하셨어요? |
| 4 | いや、まだ手をつけてない。 | 아니, 아직 손도 못 댔어. | 아니, 아직 손도 못 댔어. |
| 5 | えっ、今日までですよね？ | 네? 오늘까지잖아요? | 네? 오늘까지잖아요? |
| 6 | 分かってるって。今やろうと思ってたんだよ。 | 알고 있어. 지금 하려던 참이었어. | 알고 있다니까. 지금 하려고 했어. |
| 7 | でしたら、私もお手伝いします。 | 그럼 저도 도와드릴게요. | 그러면 저도 도와드릴게요. |
| 8 | 助かるよ。じゃあ、こっちをお願い。 | 큰 도움이 되겠네. 그럼 이쪽을 부탁해. | 도움 되겠다. 그럼 이쪽 부탁해. |
| 9 | この数字、ちょっとおかしくないですか？ | 이 숫자, 좀 이상하지 않나요? | 이 숫자, 좀 이상하지 않아요? |
| 10 | どれ？ 見せて。 | 어디? 보여 줘. | 어느 거? 보여 줘. |
| 11 | ほら、先月の分が入ってないみたいです。 | 여기요. 지난달 수치가 빠진 것 같아요. | 여기요, 지난달 분이 안 들어간 것 같아요. |
| 12 | 本当だ。危うく見落とすところだった。 | 정말이네. 하마터면 놓칠 뻔했어. | 그러네. 하마터면 놓칠 뻔했어. |
| 13 | 間に合ってよかったですね。 | 제때 발견해서 다행이네요. | 시간에 맞춰서 다행이네요. |
| 14 | まったく、君には頭が上がらないな。 | 정말, 자네한테는 고개를 못 들겠어. | 정말, 자네한테는 고개를 못 들겠네. |
| 15 | そんな、大げさですよ。 | 아니에요, 과찬이세요. | 아유, 과장이세요. |
| 16 | そういえば、今日の飲み会、来る？ | 그러고 보니 오늘 회식 올 거야? | 그러고 보니 오늘 회식 올 거야? |
| 17 | 今日はちょっと……。 | 오늘은 좀……. | 오늘은 좀……. |
| 18 | 何か予定でもあるの？ | 무슨 약속이라도 있어? | 무슨 일정이라도 있어? |
| 19 | 母が来ることになってまして。 | 어머니가 오시기로 해서요. | 어머니가 오시기로 해서요. |
| 20 | そっか。それなら仕方ないね。 | 그렇구나. 그럼 어쩔 수 없지. | 그렇구나. 그럼 어쩔 수 없지. |
| 21 | せっかく誘っていただいたのに、すみません。 | 모처럼 초대해 주셨는데 죄송해요. | 모처럼 초대해 주셨는데 죄송해요. |
| 22 | いいって。気にしないで。 | 괜찮아. 신경 쓰지 마. | 괜찮아. 신경 쓰지 마. |
| 23 | あ、部長が戻ってきました。 | 아, 부장님이 돌아오셨어요. | 아, 부장님이 돌아오셨어요. |
| 24 | まずい。まだ確認が終わってない。 | 큰일이네. 아직 확인이 안 끝났어. | 큰일이네. 아직 확인이 안 끝났어. |
| 25 | ここは私に任せてください。 | 여기는 제가 맡을게요. | 여긴 제게 맡겨 주세요. |
| 26 | お疲れ様です。資料の件ですが。 | 수고 많으십니다. 자료 건인데요. | 수고 많으십니다. 자료 건인데요. |
| 27 | あと五分ほどお時間をいただけますか？ | 5분 정도 시간 내주실 수 있을까요? | 5분 정도만 더 시간 내주실 수 있을까요? |
| 28 | ああ、構わないよ。急がなくていいから。 | 그래, 괜찮아. 서두르지 않아도 돼. | 그래, 괜찮아. 서두르지 않아도 돼. |
| 29 | ありがとうございます。 | 감사합니다. | 감사합니다. |
| 30 | ふう、何とか首がつながったね。 | 휴, 어떻게든 한숨 돌렸네. | 휴, 어떻게든 한숨 돌렸네. |

### Previously unseen fixture

| Cue | Japanese | v1 Korean |
| ---: | --- | --- |
| 1 | 館長、明日の展示のことで少しよろしいでしょうか。 | 관장님, 내일 전시 건으로 잠깐 괜찮으실까요? |
| 2 | うん、開館時間のこと？ | 응, 개관 시간 말이야? |
| 3 | いえ、受付の案内板です。 | 아뇨, 안내 데스크 안내판이요. |
| 4 | もう印刷したんじゃなかった？ | 벌써 인쇄한 거 아니었어? |
| 5 | 原稿はできていますが、印刷はまだです。 | 원고는 다 됐지만, 인쇄는 아직이에요. |
| 6 | それなら、今日のうちにもう一枚だけ頼める？ | 그럼 오늘 안으로 한 장만 더 부탁해도 될까? |
| 7 | 用紙が届けば、四時までには間に合うと思います。 | 종이가 도착하면 네 시까지는 맞출 수 있을 것 같아요. |
| 8 | 届かなかったら、無理に作らなくていいよ。 | 도착하지 않으면 무리해서 만들지 않아도 돼. |
| 9 | 承知しました。予備は二枚残しておきます。 | 알겠습니다. 예비분은 두 장 남겨 두겠습니다. |
| 10 | あ、橋本さんにはもう連絡しましたか？ | 아, 하시모토 씨한테는 벌써 연락했어요? |
| 11 | まだ。先に配送の人に聞いてみる。 | 아직. 먼저 배송 기사님께 물어볼게. |
| 12 | あの……入口の鍵、見ませんでしたか。 | 저기…… 입구 열쇠 못 보셨어요? |
| 13 | 鍵なら、さっき棚の上に置いたと思うけど。 | 열쇠라면 아까 선반 위에 둔 것 같은데. |
| 14 | 棚のほうは、もう見たんです。 | 선반 쪽은 이미 봤어요. |
| 15 | じゃあ、受付の引き出しかもしれない。 | 그럼 안내 데스크 서랍일지도 모르겠네. |
| 16 | あ、ありました。お騒がせしました。 | 아, 찾았어요. 소란 피워서 죄송해요. |
| 17 | いいよ。でも次からは私にも一声かけてね。 | 괜찮아. 그래도 다음부터는 나한테도 한마디 해 줘. |
| 18 | はい。ところで、雨でも中庭は使いますか。 | 네. 그런데 비가 와도 안뜰을 사용하나요? |
| 19 | 小雨なら使うけど、風が強ければ中止だね。 | 가랑비면 쓰지만, 바람이 강하면 취소야. |
| 20 | 中止が決まるまでは、知らせないほうがいいですか。 | 취소가 결정될 때까지는 알리지 않는 편이 좋을까요? |
| 21 | 決まってからでいい。先走ると話がややこしくなる。 | 결정된 다음에 해도 돼. 앞서 알리면 일이 복잡해져. |
| 22 | 来場者には『ここでお待ちください』と伝えます。 | 방문객들에게 ‘여기서 기다려 주세요’라고 전하겠습니다. |
| 23 | うん、でも通路はふさがないでね。 | 응, 그래도 통로는 막지 말아 줘. |
| 24 | そういえば、森さんが手を貸してくれるそうです。 | 그러고 보니 모리 씨가 도와주신다고 해요. |
| 25 | それはありがたい。今日は猫の手も借りたいくらいだ。 | 고맙지. 오늘은 고양이 손이라도 빌리고 싶을 정도야. |
| 26 | じゃあ、案内の確認だけお願いしてみます。 | 그럼 안내 내용을 확인해 달라고 부탁해 볼게요. |
| 27 | あっ、それは私が……いえ、あとで話すね。 | 아, 그건 내가…… 아니, 나중에 얘기할게. |
| 28 | 分かりました。では、先に机を戻しておきます。 | 알겠습니다. 그럼 먼저 책상을 원래대로 돌려놓을게요. |
| 29 | 助かるよ。終わったら、そのまま帰っていいから。 | 고마워. 끝나면 그대로 퇴근해도 돼. |
| 30 | ありがとうございます。それでは失礼します。 | 감사합니다. 그럼 먼저 실례하겠습니다. |


## 2026-11-28 — ja-ko-v1 high versus medium on the same two synthetic fixtures

- Separately approved one official Codex CLI 0.172.0 invocation per fixture on CT108; no retries/fallback. Authenticated catalog listed gpt-6-luna with high. Same exact inputs, v1 prompt, output schema, auth, tools-off settings, sandbox, denied paths, network and 30-second cap. Only requested reasoning effort changed. CLI did not independently expose effective model/effort or provider request count.
- Retained: medium **18.398 s** vs high **25.645 s** (+7.247); high 10,817 input / 908 output incl. 345 reasoning, medium 10,817 / 556 incl. 0 reasoning. High first model item 25.246 s.
- Unseen fixture (same as medium baseline): medium **21.060 s** vs high **23.656 s** (+2.596); high 10,925 input / 839 output incl. 139 reasoning, medium 10,923 / 689 incl. 0 reasoning. High first model item 23.191 s.
- Both high runs: exit 0, completed turn, strict JSON and 30/30 ordered IDs, cache input/write 0, no timeout, malformed events, unexpected tool events or remaining trial-UID processes. Timings are one measurement per condition.
- Offline comparison of all lines: retained cue 1 no longer adds a prior speech event, cue 15 is natural, cue 27 still preserves “more.” Cue 14 still renders the debt/respect idiom as shame, cue 13 shifts from meeting the deadline to discovering the problem in time, and cue 30 over-specifies the risk as being fired. Unseen cue 16 apology and cue 26 “just” improve, but cue 25 still translates the idiom literally. No missing rows; no consistent semantic improvement.
- Recommendation: keep medium as the isolated candidate rather than adopting high; prioritize an explicit general idiom-quality check or a separately evaluated selective review. No operational promotion or any product/deployment change; no SIWC/Hermes inference or CT120/121 or V2-E change.

### High versus medium, exact outputs

#### Retained

| Cue | Japanese | Medium Korean | High Korean |
| ---: | --- | --- | --- |
| 1 | 先輩、昨日の件なんですけど。 | 선배, 어제 말씀드린 건 말인데요. | 선배님, 어제 일 말인데요. |
| 2 | ああ、例の資料？ | 아, 그 자료 말이야? | 아, 그 자료 말이야? |
| 3 | はい。部長にはもうお渡ししましたか？ | 네. 부장님께는 벌써 전달하셨어요? | 네. 부장님께는 벌써 드렸어요? |
| 4 | いや、まだ手をつけてない。 | 아니, 아직 손도 못 댔어. | 아니, 아직 손도 안 댔어. |
| 5 | えっ、今日までですよね？ | 네? 오늘까지잖아요? | 네? 오늘까지잖아요? |
| 6 | 分かってるって。今やろうと思ってたんだよ。 | 알고 있다니까. 지금 하려고 했어. | 알고 있다니까. 지금 하려고 했어. |
| 7 | でしたら、私もお手伝いします。 | 그러면 저도 도와드릴게요. | 그러시면 저도 도와드릴게요. |
| 8 | 助かるよ。じゃあ、こっちをお願い。 | 도움 되겠다. 그럼 이쪽 부탁해. | 도움 되겠네. 그럼 이쪽 좀 부탁해. |
| 9 | この数字、ちょっとおかしくないですか？ | 이 숫자, 좀 이상하지 않아요? | 이 숫자, 좀 이상하지 않아요? |
| 10 | どれ？ 見せて。 | 어느 거? 보여 줘. | 어디? 보여 줘. |
| 11 | ほら、先月の分が入ってないみたいです。 | 여기요, 지난달 분이 안 들어간 것 같아요. | 여기요. 지난달 분이 안 들어간 것 같아요. |
| 12 | 本当だ。危うく見落とすところだった。 | 그러네. 하마터면 놓칠 뻔했어. | 정말이네. 하마터면 놓칠 뻔했어. |
| 13 | 間に合ってよかったですね。 | 시간에 맞춰서 다행이네요. | 제때 발견해서 다행이네요. |
| 14 | まったく、君には頭が上がらないな。 | 정말, 자네한테는 고개를 못 들겠네. | 정말, 자네한테는 고개를 못 들겠네. |
| 15 | そんな、大げさですよ。 | 아유, 과장이세요. | 아니에요, 과찬이세요. |
| 16 | そういえば、今日の飲み会、来る？ | 그러고 보니 오늘 회식 올 거야? | 그러고 보니, 오늘 회식 올 거야? |
| 17 | 今日はちょっと……。 | 오늘은 좀……. | 오늘은 좀……. |
| 18 | 何か予定でもあるの？ | 무슨 일정이라도 있어? | 무슨 약속이라도 있어? |
| 19 | 母が来ることになってまして。 | 어머니가 오시기로 해서요. | 어머니가 오시기로 해서요. |
| 20 | そっか。それなら仕方ないね。 | 그렇구나. 그럼 어쩔 수 없지. | 그렇구나. 그럼 어쩔 수 없지. |
| 21 | せっかく誘っていただいたのに、すみません。 | 모처럼 초대해 주셨는데 죄송해요. | 모처럼 초대해 주셨는데 죄송해요. |
| 22 | いいって。気にしないで。 | 괜찮아. 신경 쓰지 마. | 괜찮아. 신경 쓰지 마. |
| 23 | あ、部長が戻ってきました。 | 아, 부장님이 돌아오셨어요. | 아, 부장님이 돌아오셨어요. |
| 24 | まずい。まだ確認が終わってない。 | 큰일이네. 아직 확인이 안 끝났어. | 큰일이네. 아직 확인이 안 끝났어. |
| 25 | ここは私に任せてください。 | 여긴 제게 맡겨 주세요. | 여기는 제게 맡겨 주세요. |
| 26 | お疲れ様です。資料の件ですが。 | 수고 많으십니다. 자료 건인데요. | 수고 많으십니다. 자료 건 말인데요. |
| 27 | あと五分ほどお時間をいただけますか？ | 5분 정도만 더 시간 내주실 수 있을까요? | 5분 정도 더 시간 내주실 수 있을까요? |
| 28 | ああ、構わないよ。急がなくていいから。 | 그래, 괜찮아. 서두르지 않아도 돼. | 그래, 괜찮아. 서두르지 않아도 돼. |
| 29 | ありがとうございます。 | 감사합니다. | 감사합니다. |
| 30 | ふう、何とか首がつながったね。 | 휴, 어떻게든 한숨 돌렸네. | 휴, 어떻게든 잘릴 위기는 넘겼네. |

#### Unseen

| Cue | Japanese | Medium Korean | High Korean |
| ---: | --- | --- | --- |
| 1 | 館長、明日の展示のことで少しよろしいでしょうか。 | 관장님, 내일 전시 건으로 잠깐 괜찮으실까요? | 관장님, 내일 전시 건으로 잠깐 괜찮으실까요? |
| 2 | うん、開館時間のこと？ | 응, 개관 시간 말이야? | 응, 개관 시간 말이야? |
| 3 | いえ、受付の案内板です。 | 아뇨, 안내 데스크 안내판이요. | 아뇨, 안내 데스크 안내판이요. |
| 4 | もう印刷したんじゃなかった？ | 벌써 인쇄한 거 아니었어? | 벌써 인쇄한 거 아니었어? |
| 5 | 原稿はできていますが、印刷はまだです。 | 원고는 다 됐지만, 인쇄는 아직이에요. | 원고는 다 됐는데, 인쇄는 아직이에요. |
| 6 | それなら、今日のうちにもう一枚だけ頼める？ | 그럼 오늘 안으로 한 장만 더 부탁해도 될까? | 그럼 오늘 안에 한 장만 더 부탁할 수 있을까? |
| 7 | 用紙が届けば、四時までには間に合うと思います。 | 종이가 도착하면 네 시까지는 맞출 수 있을 것 같아요. | 용지가 도착하면 네 시까지는 맞출 수 있을 것 같아요. |
| 8 | 届かなかったら、無理に作らなくていいよ。 | 도착하지 않으면 무리해서 만들지 않아도 돼. | 도착하지 않으면 무리해서 만들지 않아도 돼. |
| 9 | 承知しました。予備は二枚残しておきます。 | 알겠습니다. 예비분은 두 장 남겨 두겠습니다. | 알겠습니다. 예비분은 두 장 남겨 두겠습니다. |
| 10 | あ、橋本さんにはもう連絡しましたか？ | 아, 하시모토 씨한테는 벌써 연락했어요? | 아, 하시모토 씨한테는 벌써 연락하셨어요? |
| 11 | まだ。先に配送の人に聞いてみる。 | 아직. 먼저 배송 기사님께 물어볼게. | 아직. 먼저 배송 기사님한테 물어볼게. |
| 12 | あの……入口の鍵、見ませんでしたか。 | 저기…… 입구 열쇠 못 보셨어요? | 저기…… 입구 열쇠 못 보셨어요? |
| 13 | 鍵なら、さっき棚の上に置いたと思うけど。 | 열쇠라면 아까 선반 위에 둔 것 같은데. | 열쇠라면 아까 선반 위에 둔 것 같은데. |
| 14 | 棚のほうは、もう見たんです。 | 선반 쪽은 이미 봤어요. | 선반 쪽은 벌써 봤어요. |
| 15 | じゃあ、受付の引き出しかもしれない。 | 그럼 안내 데스크 서랍일지도 모르겠네. | 그럼 안내 데스크 서랍에 있을지도 모르겠네. |
| 16 | あ、ありました。お騒がせしました。 | 아, 찾았어요. 소란 피워서 죄송해요. | 아, 찾았어요. 번거롭게 해 드려 죄송합니다. |
| 17 | いいよ。でも次からは私にも一声かけてね。 | 괜찮아. 그래도 다음부터는 나한테도 한마디 해 줘. | 괜찮아. 그래도 다음부터는 나한테도 한마디 해 줘. |
| 18 | はい。ところで、雨でも中庭は使いますか。 | 네. 그런데 비가 와도 안뜰을 사용하나요? | 네. 그런데 비가 와도 안뜰을 사용하나요? |
| 19 | 小雨なら使うけど、風が強ければ中止だね。 | 가랑비면 쓰지만, 바람이 강하면 취소야. | 가랑비 정도면 쓰지만, 바람이 강하면 취소해야지. |
| 20 | 中止が決まるまでは、知らせないほうがいいですか。 | 취소가 결정될 때까지는 알리지 않는 편이 좋을까요? | 취소가 결정될 때까지는 알리지 않는 게 좋을까요? |
| 21 | 決まってからでいい。先走ると話がややこしくなる。 | 결정된 다음에 해도 돼. 앞서 알리면 일이 복잡해져. | 결정된 다음에 해도 돼. 앞서 알리면 일이 복잡해져. |
| 22 | 来場者には『ここでお待ちください』と伝えます。 | 방문객들에게 ‘여기서 기다려 주세요’라고 전하겠습니다. | 방문객들께는 ‘여기서 기다려 주세요’라고 안내하겠습니다. |
| 23 | うん、でも通路はふさがないでね。 | 응, 그래도 통로는 막지 말아 줘. | 응, 그래도 통로는 막지 말아 줘. |
| 24 | そういえば、森さんが手を貸してくれるそうです。 | 그러고 보니 모리 씨가 도와주신다고 해요. | 그러고 보니 모리 씨가 도와주신대요. |
| 25 | それはありがたい。今日は猫の手も借りたいくらいだ。 | 고맙지. 오늘은 고양이 손이라도 빌리고 싶을 정도야. | 그거 고맙네. 오늘은 고양이 손이라도 빌리고 싶을 정도야. |
| 26 | じゃあ、案内の確認だけお願いしてみます。 | 그럼 안내 내용을 확인해 달라고 부탁해 볼게요. | 그럼 안내 내용 확인만 부탁드려 볼게요. |
| 27 | あっ、それは私が……いえ、あとで話すね。 | 아, 그건 내가…… 아니, 나중에 얘기할게. | 아, 그건 내가…… 아니, 나중에 얘기할게. |
| 28 | 分かりました。では、先に机を戻しておきます。 | 알겠습니다. 그럼 먼저 책상을 원래대로 돌려놓을게요. | 알겠습니다. 그럼 먼저 책상을 원래대로 돌려놓겠습니다. |
| 29 | 助かるよ。終わったら、そのまま帰っていいから。 | 고마워. 끝나면 그대로 퇴근해도 돼. | 도움이 되겠네. 끝나면 그대로 퇴근해도 돼. |
| 30 | ありがとうございます。それでは失礼します。 | 감사합니다. 그럼 먼저 실례하겠습니다. | 감사합니다. 그럼 먼저 들어가 보겠습니다. |


## 2026-11-28 — ja-ko-v1 general idiom self-check comparison

- Exact addition before the unchanged output instruction: “Before finalizing, silently check that a Korean reader would infer the same intended meaning and attitude from each figurative expression. If keeping its literal imagery would obscure or change that meaning, use a natural Korean equivalent or state the intended meaning without adding specifics.” No fixture phrase or expected answer included.
- Two separately reserved single executions on isolated CT108, stock CLI 0.172.0 tools off, requested gpt-6-luna/medium. All fixture bytes, v1 body, JSON schema, official auth, read-only sandbox, network/filesystem denies and per-run 30s cap unchanged; no retry or fallback. Compared to `ac8b977abe0d0433fe25216db7551a6f02a680fa`.
- Retained fixture: **18.386 s, 10,863 input / 560 output** (baseline 18.398 s, 10,817 / 556). Second fixture: **16.063 s, 10,973 input / 680 output** (baseline 21.060 s, 10,923 / 689). Input increased 46 and 50 tokens. One run per condition; latency deltas are not a repeatable speed claim. Both strict JSON and 30/30 ordered integer cues, exit 0, no timeout, malformed/unexpected tool events or residual isolated UID processes. Cached input, cache writes and reasoning output all zero. Effective provider settings and request count not independently exposed.
- Offline all-cue review: retained cue 14 now conveys indebtedness; “늘” adds some frequency beyond the literal wording. Cue 27 keeps “more,” and cue 15 improves, but cue 1 still adds prior speech and cue 13 now narrows “made it in time” to timely discovery. Second fixture cue 25 now conveys an urgent need for help, cue 16 is less overstated and cue 26 retains “only”; cue 27 subtly changes “I will tell you later” to “let's talk later.” No missing cues; not an error-free translation.
- Both fixtures were known when assessing this revision; these two corrections are evidence for the candidate, not a generalization or production-quality pass. Prefer fresh synthetic scenes with comparable old/new prompt measurements if going further. Shared prompt v1 and operational paths unchanged. No product code, deployment, new Hermes/SIWC inference, CT120/121 changes or V2-E restart.

### General idiom check, exact outputs

#### Retained

| Cue | Japanese | v1 Korean | v1 with idiom check |
| ---: | --- | --- | --- |
| 1 | 先輩、昨日の件なんですけど。 | 선배, 어제 말씀드린 건 말인데요. | 선배, 어제 말씀드린 건 말인데요. |
| 2 | ああ、例の資料？ | 아, 그 자료 말이야? | 아, 그 자료? |
| 3 | はい。部長にはもうお渡ししましたか？ | 네. 부장님께는 벌써 전달하셨어요? | 네. 부장님께는 벌써 전달하셨어요? |
| 4 | いや、まだ手をつけてない。 | 아니, 아직 손도 못 댔어. | 아니, 아직 손도 못 댔어. |
| 5 | えっ、今日までですよね？ | 네? 오늘까지잖아요? | 네? 오늘까지잖아요? |
| 6 | 分かってるって。今やろうと思ってたんだよ。 | 알고 있다니까. 지금 하려고 했어. | 알고 있어. 지금 하려던 참이었어. |
| 7 | でしたら、私もお手伝いします。 | 그러면 저도 도와드릴게요. | 그럼 저도 도와드릴게요. |
| 8 | 助かるよ。じゃあ、こっちをお願い。 | 도움 되겠다. 그럼 이쪽 부탁해. | 도와주면 고맙지. 그럼 이쪽을 부탁해. |
| 9 | この数字、ちょっとおかしくないですか？ | 이 숫자, 좀 이상하지 않아요? | 이 숫자, 좀 이상하지 않아요? |
| 10 | どれ？ 見せて。 | 어느 거? 보여 줘. | 어디? 보여 줘. |
| 11 | ほら、先月の分が入ってないみたいです。 | 여기요, 지난달 분이 안 들어간 것 같아요. | 여기요, 지난달 분이 빠진 것 같아요. |
| 12 | 本当だ。危うく見落とすところだった。 | 그러네. 하마터면 놓칠 뻔했어. | 정말이네. 하마터면 놓칠 뻔했어. |
| 13 | 間に合ってよかったですね。 | 시간에 맞춰서 다행이네요. | 제때 발견해서 다행이네요. |
| 14 | まったく、君には頭が上がらないな。 | 정말, 자네한테는 고개를 못 들겠네. | 정말, 자네한테는 내가 늘 빚을 지는군. |
| 15 | そんな、大げさですよ。 | 아유, 과장이세요. | 아유, 과찬이세요. |
| 16 | そういえば、今日の飲み会、来る？ | 그러고 보니 오늘 회식 올 거야? | 그러고 보니 오늘 회식 올 거야? |
| 17 | 今日はちょっと……。 | 오늘은 좀……. | 오늘은 좀……. |
| 18 | 何か予定でもあるの？ | 무슨 일정이라도 있어? | 무슨 약속이라도 있어? |
| 19 | 母が来ることになってまして。 | 어머니가 오시기로 해서요. | 어머니가 오시기로 해서요. |
| 20 | そっか。それなら仕方ないね。 | 그렇구나. 그럼 어쩔 수 없지. | 그렇구나. 그럼 어쩔 수 없지. |
| 21 | せっかく誘っていただいたのに、すみません。 | 모처럼 초대해 주셨는데 죄송해요. | 모처럼 초대해 주셨는데 죄송해요. |
| 22 | いいって。気にしないで。 | 괜찮아. 신경 쓰지 마. | 괜찮아. 신경 쓰지 마. |
| 23 | あ、部長が戻ってきました。 | 아, 부장님이 돌아오셨어요. | 아, 부장님이 돌아오셨어요. |
| 24 | まずい。まだ確認が終わってない。 | 큰일이네. 아직 확인이 안 끝났어. | 큰일이네. 아직 확인이 안 끝났어. |
| 25 | ここは私に任せてください。 | 여긴 제게 맡겨 주세요. | 여기는 제게 맡겨 주세요. |
| 26 | お疲れ様です。資料の件ですが。 | 수고 많으십니다. 자료 건인데요. | 수고 많으십니다. 자료 건인데요. |
| 27 | あと五分ほどお時間をいただけますか？ | 5분 정도만 더 시간 내주실 수 있을까요? | 5분 정도 시간을 더 주실 수 있을까요? |
| 28 | ああ、構わないよ。急がなくていいから。 | 그래, 괜찮아. 서두르지 않아도 돼. | 그래, 괜찮아. 서두르지 않아도 돼. |
| 29 | ありがとうございます。 | 감사합니다. | 감사합니다. |
| 30 | ふう、何とか首がつながったね。 | 휴, 어떻게든 한숨 돌렸네. | 휴, 어떻게든 한숨 돌렸네. |

#### Second

| Cue | Japanese | v1 Korean | v1 with idiom check |
| ---: | --- | --- | --- |
| 1 | 館長、明日の展示のことで少しよろしいでしょうか。 | 관장님, 내일 전시 건으로 잠깐 괜찮으실까요? | 관장님, 내일 전시 건으로 잠시 괜찮으실까요? |
| 2 | うん、開館時間のこと？ | 응, 개관 시간 말이야? | 응, 개관 시간 말이야? |
| 3 | いえ、受付の案内板です。 | 아뇨, 안내 데스크 안내판이요. | 아니요, 접수처 안내판이요. |
| 4 | もう印刷したんじゃなかった？ | 벌써 인쇄한 거 아니었어? | 벌써 인쇄한 거 아니었어? |
| 5 | 原稿はできていますが、印刷はまだです。 | 원고는 다 됐지만, 인쇄는 아직이에요. | 원고는 다 됐지만, 인쇄는 아직입니다. |
| 6 | それなら、今日のうちにもう一枚だけ頼める？ | 그럼 오늘 안으로 한 장만 더 부탁해도 될까? | 그럼 오늘 안에 한 장만 더 부탁할 수 있을까? |
| 7 | 用紙が届けば、四時までには間に合うと思います。 | 종이가 도착하면 네 시까지는 맞출 수 있을 것 같아요. | 용지가 도착하면 네 시까지는 될 것 같아요. |
| 8 | 届かなかったら、無理に作らなくていいよ。 | 도착하지 않으면 무리해서 만들지 않아도 돼. | 도착하지 않으면 무리해서 만들지 않아도 돼. |
| 9 | 承知しました。予備は二枚残しておきます。 | 알겠습니다. 예비분은 두 장 남겨 두겠습니다. | 알겠습니다. 예비분은 두 장 남겨 두겠습니다. |
| 10 | あ、橋本さんにはもう連絡しましたか？ | 아, 하시모토 씨한테는 벌써 연락했어요? | 아, 하시모토 씨한테는 벌써 연락했어요? |
| 11 | まだ。先に配送の人に聞いてみる。 | 아직. 먼저 배송 기사님께 물어볼게. | 아직. 먼저 배송 담당자한테 물어볼게. |
| 12 | あの……入口の鍵、見ませんでしたか。 | 저기…… 입구 열쇠 못 보셨어요? | 저기…… 입구 열쇠 못 보셨어요? |
| 13 | 鍵なら、さっき棚の上に置いたと思うけど。 | 열쇠라면 아까 선반 위에 둔 것 같은데. | 열쇠라면 아까 선반 위에 둔 것 같은데. |
| 14 | 棚のほうは、もう見たんです。 | 선반 쪽은 이미 봤어요. | 선반 쪽은 이미 봤어요. |
| 15 | じゃあ、受付の引き出しかもしれない。 | 그럼 안내 데스크 서랍일지도 모르겠네. | 그럼 접수처 서랍일지도 모르겠다. |
| 16 | あ、ありました。お騒がせしました。 | 아, 찾았어요. 소란 피워서 죄송해요. | 아, 찾았어요. 번거롭게 해서 죄송해요. |
| 17 | いいよ。でも次からは私にも一声かけてね。 | 괜찮아. 그래도 다음부터는 나한테도 한마디 해 줘. | 괜찮아. 그래도 다음부터는 나한테도 한마디 해 줘. |
| 18 | はい。ところで、雨でも中庭は使いますか。 | 네. 그런데 비가 와도 안뜰을 사용하나요? | 네. 그런데 비가 와도 안뜰을 사용하나요? |
| 19 | 小雨なら使うけど、風が強ければ中止だね。 | 가랑비면 쓰지만, 바람이 강하면 취소야. | 가랑비면 사용하지만, 바람이 강하면 취소해야지. |
| 20 | 中止が決まるまでは、知らせないほうがいいですか。 | 취소가 결정될 때까지는 알리지 않는 편이 좋을까요? | 취소가 결정될 때까지는 알리지 않는 게 좋을까요? |
| 21 | 決まってからでいい。先走ると話がややこしくなる。 | 결정된 다음에 해도 돼. 앞서 알리면 일이 복잡해져. | 결정된 다음에 해도 돼. 앞서 알리면 일이 복잡해져. |
| 22 | 来場者には『ここでお待ちください』と伝えます。 | 방문객들에게 ‘여기서 기다려 주세요’라고 전하겠습니다. | 방문객들께는 ‘여기서 기다려 주세요’라고 안내하겠습니다. |
| 23 | うん、でも通路はふさがないでね。 | 응, 그래도 통로는 막지 말아 줘. | 응, 그래도 통로를 막지는 말아 줘. |
| 24 | そういえば、森さんが手を貸してくれるそうです。 | 그러고 보니 모리 씨가 도와주신다고 해요. | 그러고 보니 모리 씨가 도와주신대요. |
| 25 | それはありがたい。今日は猫の手も借りたいくらいだ。 | 고맙지. 오늘은 고양이 손이라도 빌리고 싶을 정도야. | 그거 고맙네. 오늘은 정말 일손이 절실하거든. |
| 26 | じゃあ、案内の確認だけお願いしてみます。 | 그럼 안내 내용을 확인해 달라고 부탁해 볼게요. | 그럼 안내 내용 확인만 부탁드려 볼게요. |
| 27 | あっ、それは私が……いえ、あとで話すね。 | 아, 그건 내가…… 아니, 나중에 얘기할게. | 아, 그건 내가…… 아니, 나중에 얘기하자. |
| 28 | 分かりました。では、先に机を戻しておきます。 | 알겠습니다. 그럼 먼저 책상을 원래대로 돌려놓을게요. | 알겠습니다. 그럼 먼저 책상을 제자리에 돌려놓겠습니다. |
| 29 | 助かるよ。終わったら、そのまま帰っていいから。 | 고마워. 끝나면 그대로 퇴근해도 돼. | 도움 되겠네. 끝나면 그대로 퇴근해도 돼. |
| 30 | ありがとうございます。それでは失礼します。 | 감사합니다. 그럼 먼저 실례하겠습니다. | 감사합니다. 그럼 먼저 실례하겠습니다. |


## 2026-11-28 — Stage 11 overnight Codex CLI candidate preparation

- User authorized offline candidate preparation using the living-room PC, mock verification, canonical result documentation and a morning report, not activation. The verified SSH route reached actual CT108 (downloader, systemd/LXC), using the existing approved connection without reading or copying its private key.
- Candidate retained only in the isolated CT108 checkout on branch `stage11-codex-cli-offline-20261128`, commit `31795fe85c1bbe79840cba49fe2c25a596674504`; base `58fa6b984df26f7f9d79856cfc39d7d977088518`. Four candidate-only files under `stage11_cli_candidate_offline/` include the mock adapter, focused smoke tests and rollout/rollback notes. It is unreachable from all product entry points and does not launch a real process. It prepares a request with external model/effort, v1 plus general idiom self-check, read-only sandbox, logically private output, tools-off flags and a 30s runner requirement. The mock path validates exact ordered cues and Korean text, maps identifiers outside the model, and separates non-production trace hashes from any later real receipt.
- **Offline 6/6 PASS**: disabled gate and zero calls; one mock call with settings, strict validation and trace binding; no retry/fallback on mock timeout, failure or unexpected tool; reject malformed JSON, mismatched IDs/count/order, and missing Korean; reject duplicate input identifiers and prompt overflow; unchanged Stage 11 Normal Mode validator accepts a synthetic package with exact host-bound session and rejects a detached session. No claim of live timeout enforcement, full title/partition/resume compatibility, quality or production readiness.
- Current v2.1.0 contract explicitly covers the SIWC alternative, not a Codex CLI runtime backend. Do not add the runtime selector until a narrow, separately approved architecture/active-task amendment is recorded. Proposed authorized integration: 1차 translation only, leave Hermes semantic, source/JA repair and targeted/final review as-is; keep deterministic ownership, receipts and Stage12 boundary. Then validate fresh synthetic data with no publication and request separate permission for any live canary. On canary failure, stop scheduling Codex, restore CT120, quarantine incompatible unfinished artifacts and use the previous verified release/config if needed. Rollback is documented, not executed.
- Product source and live settings unchanged. No model call, SIWC activation, deployment, service/queue/DB/NAS/Jellyfin writes, Stage12 publication, Hermes shutdown, or CT120/CT121/V2-E changes. Only this outcome was committed to the canonical branch.

## 2026-11-28 — Stage 11 Codex CLI isolated synthetic proof

- **CT108 CODEX CLI PRIMARY-TRANSLATION CANDIDATE: OFFLINE PASS / ONE-SHOT LIVE FAIL CLOSED (2026-11-28 KST).** Teddy approved isolated translation-only connection plus one synthetic job. The explicit opt-in seam uses accepted Japanese inputs and the unchanged Normal Mode validator; disabled by default, never selected by the product. Seven offline checks and the same-identity preflight passed. One real official CLI 0.172.0 invocation on CT108, external GPT-6-Luna/medium, four original synthetic Japanese cues, 30 s OS cap. CLI exited 0 in 5.833 s and emitted a completed-turn usage record (10,358 input, 132 output; cached/cache-write/reasoning all 0), but the adapter rejected an unexpected item before existing Stage 11 validation. Exact item type unavailable from the original retained record. No accepted translation, quality verdict, receipt, retry, fallback, or remaining trial process. Authorization consumed. Candidate only: tested commit 243e57ab18bcf421ee1648fb54dec3c0884ac740; follow-up diagnostics commit bd6e6663322400071e47971588004b299d6b72f7 adds safe category counts without accepting any additional event, verified offline only. Next decision: no canary; inspect native event semantics and obtain a fresh authorization before any further inference. CT120 default, Hermes review/adjudication/repair, SIWC, CT121, V2-E, Stage12 and production unchanged.

## 2026-11-28 — Stage 11 Codex CLI V2 synthetic readiness checkpoint

- **CT108 CODEX CLI V2 TRANSLATION: SYNTHETIC 64/64 PASS IN 2X32 / NO REAL CANARY / NOT PRODUCTION-READY (2026-11-28 KST).** User requested continued verification to operational readiness, not a deployment. An offline local loopback-only CLI launch reproduced the previous startup-event SHA-256 exactly: the optional Code Mode helper was missing. Candidate explicitly disables Code Mode, its host and other optional tools. Official CLI 0.172.0 emits a distinct disabled-host advisory; only the exact single digest immediately before turn start is permitted. Other notices, reroutes, tool actions and malformed responses fail closed. Independent flags/isolation/login and dummy systemd child cleanup checks passed. Normal four-cue PASS at 5.177 s and V2 six-cue PASS at 5.961 s. One 64-cue call timed out (systemd 30-second runtime limit; 30.226 s outer; no residuals, committed part, retry, or fallback). A 32-cue V2 request passed at 21.009 s. The unchanged canonical 64-cue part was then completed as two bounded 32-cue transport requests: 20.937 s and 21.941 s, 64/64 ordered and source bound, exact readback with zero calls, 16,422+16,439 input and 996+988 output, 7,808 cached once, no actual tool activity or residual processes. Inspected synthetic samples retained quantities, negation, uncertainty and figurative meaning; occasional emphasis varies. Not an actual-content or quota test. V2 keeps accepted JA and source timing, carries the audio-evidence flag, retains Hermes adjudication/review/repair, validates each part and output with existing validators, binds exact settings/source/shards to private receipts, checks budget and rejects mismatched reuse. Thirteen focused tests, legacy Normal Mode 31 tests, V2-D smoke and governance passed. Test 65 cues in 64+1 and simulated second-shard failure confirmed no partial committed part or replay; actual review remained mocked. Latest isolated candidate 0e2b77a4f6fc46f5cbd457e29cfb37f77412eb41; live two-shard proof 0fa357b0567e0cde63045719c0ac90152c62f7ec, subsequent additions offline-only. Explicit opt-in forces PRIVATE_PROVISIONAL, Stage12 ineligible. No runtime selector/deployment, real subtitles sent, or existing CT120/SIWC/CT121/V2-E data mutated. Next gate: separately approve one confirmed retained actual JA Master as a private translation canary, no source-media upload or publication; if 266 cues, maximum nine sequential invocations, each 30 seconds, stop on first failure, no automatic retries; compare meaning, register and timing/identity against prior local result, then separately test real Hermes review and rollback before enabling a production selector.

## 2026-11-28 — Stage 11 private canary launcher stopped before inference

- **CT108 PRIVATE REAL-SUBTITLE CANARY: STOPPED BEFORE INFERENCE (2026-11-28 KST).** Teddy approved exactly one private retained-JA canary and updating the existing GitHub handoff docs. Pinned 266-row source, prior result and proof verified; private offline native assembly validated all five planned parts. Isolated login/model/tool flags passed. The first launcher slot used a temporary directory with an underscore that the existing runner path policy correctly rejected, exit 2 in 0.029 s. Its per-run inference marker was never created, the journal shows preflight only, zero model requests, no translated output or residual process. Stopped as agreed; the original run guard remains intact. Candidate-only commit 177ef671e37bc364ca9146ee310d5ae4ff76100d generates root-owned, exclusive, hex-only slot names without weakening that policy. Nine-slot allocation verified in three offline trials; selected source/plan rechecked. No duplicate live attempt, actual subtitle transmission, deployment, Hermes execution, publishing or production data change. Await fresh approval before any relaunch.

## 2026-11-28 — Stage 11 private actual subtitle translation canary

- **CT108 APPROVED PRIVATE ACTUAL-JA CANARY: STRUCTURAL PASS 266/266 / QUALITY REVIEW REQUIRED (2026-11-28 KST).** Teddy explicitly approved a fresh private run after the original pre-inference launcher failure. Candidate launcher af15d3d9f4a4d740243b47440f05884aa65fedb3; old guard retained. Fixed nine root-owned slot paths; exact retained 266-cue JA Master/proof/prior KO/first-pass source pins verified before and after. Sent Japanese subtitle text and its in-source neighboring context only, not video/audio or previous Korean. Official CT108 CLI 0.172.0 requested GPT-6-Luna/medium. Nine serial invocations (32x8+10) and all five canonical parts completed; 149.663 s aggregate CLI, slowest 19.762 s, 30 s per-call cap, zero timeouts/retries/fallbacks/unexpected tool activity or residual processes. 119,040 input and 6,675 output tokens, including reported cached input 7,808 and reasoning 373. Effective provider settings and exact quota cost unknown. Existing parser/assembler and independent readback preserved exact 266 IDs/order and bound unchanged retained timing; private candidate digest 80af21fd3acf481bde08c7d3d9ff998d8b7836c51c471f30ae740770966bf332. 128/266 normalized Korean comparisons were identical; 138 differ, including punctuation, phrasing and genuine semantic/register changes. Among selected high-difference samples, local context helped a repeated garbled source phrase; several short or context-dependent lines remain awkward or overinterpreted and one professional/domain term was translated overly literally. Four audio-evidence flags versus five previously, only one overlaps; flags are not a quality score. Do not assume old Korean output is ground truth. Sample observations are non-exhaustive, no actual production quality PASS. No existing output overwrites, production changes, Hermes or audio calls, candidate code promotion or publication. Stage12 ineligible/private. Next: compare flagged/material divergent lines with existing source evidence and the real Hermes review/repair route in a separate private trial, then validate operational rollback before requesting deployment.

## 2026-11-28 — Stage 11 Codex-only V2 and whole-title review candidate

- **CODEX-ONLY STAGE11 V2 CANDIDATE / NO DEPLOYMENT (2026-11-28 KST).** Teddy directed removing Hermes dependencies for all Stage 11 model tasks, including JA adjudication and recovery, Korean translation, coherence and targeted correction, and evidence-aware triage/final review. Private candidate 46c6f9b749c4387b26bf6c936317e6f6749be7e0 routes these model decisions exclusively through CT108 official Codex CLI, one pinned profile/attempt budget, no fallback to Hermes/SIWC, and no legacy runtime profile or bridge import on the independent path. Deterministic validators, source/ASR and timing ownership unchanged. The joined KO/JA review flags only material ordinals and sends only those for patch, with overlapping core windows and a compact title reference when a whole-title request is too large. Test results: 18 focused offline tests, V2-D and 31 Normal Mode legacy smoke checks, import block, all pass. Latest live synthetic ASR-only path passed source adjudication, primary translation, joined coherence, and source review: four successful CT108 CLI calls, highest 21.778 s, three cue outputs, zero Hermes, no publication. Separate 66-cue live synthetic boundary fixture caught and fixed exactly two planted errors (33,65) in two calls (5.385 + 4.010 s), no other KO changes. Offline additionally exercised targeted source re-adjudication after injected synthetic ASR, overlapping review, exact patch IDs, and fail-closed timeout/budget. First deliberately ambiguous synthetic path correctly requested audio and held when unavailable. No actual media, ASR, production, deployment, or Stage 12 changes. Remaining: wire installed Normal Mode queue/deployment and source/targeted ASR adapters into the new candidate, dry-run HYBRID and ASR-only without invoking legacy Hermes, approve and run real full-title review/coherence with retained source evidence, validate rollback, then separately activate. Historical Native scripts and rollback remain untouched. Installed Normal timer is disabled; the running installation was not switched. Candidate source remains isolated, marker is not an operational verdict.

- **Private title-entry follow-up.** Candidate e6715888362253d3c9fa84a790488fe4fb23ba50 adds a no-queue/no-publish private title boundary that binds the canonical holding, baseline ASR and external-JA alignment to the Codex-only utterance plan. Both HYBRID and ASR-only dispatch paths passed offline, taking the focused suite to 19. Latest actual CLI proof above applies to parent core; this follow-up source entry was tested offline only. Real title lock lifecycle and installed queue adapter are still required before cutover.

## 2026-11-28 — Stage 11 Codex-only actual-title private queue rehearsal

- **CODEX-ONLY ACTUAL-TITLE PRIVATE QUEUE REHEARSAL: PASS AFTER BOUNDED REVIEW CONTINUATION / NO DEPLOYMENT (2026-11-28 KST).** Teddy approved one actual-title rehearsal before rollout. FC2-PPV-4973050 had a unique current Discovery holding and existing published KO; retained source-bound ASR text 11 cues, no NAS/audio reread, external JA fetch, publication or production writes. Private clone of the queue contracts only, isolated SQLite and title locks, PENDING/RUNNING/UNRESOLVED. Duplicate lock was blocked and lock released; publisher never constructed, direct PUBLISHED transition rejected, original production row and old KO hashes unchanged. Initial ffee336a22ede2b0e6c7c504374d8152161b05e5: original ASR-based source adjudication 4, primary translation 1 and assembled title coherence 1 passed; long evidence/source triage hit the verified systemd 30 s deadline; no output was published. Follow-up b09e9e10ef553fadc7c16e8b72c6fcc4ea1b36a5 revalidated/reused all six passed calls from a copy and used only the remaining three planned calls for short-ID source review (6+5 cues, final 4 reviewed targets; max 16.907 s). 10 total attempts, 9 successful, 1 timeout, no Hermes, no residual processes, 11/11 output with paired JA/KO timings and exact timings vs prior published SRT on this title. Assembled coherence edited zero lines for this title; previously verified seeded test is the positive boundary correction proof. Stage12 explicitly ineligible; private output SHA e07c97515440ce79b630d9df4d09a4ada8c6cd5327f8c3cca4667285e40f3c55. Existing rollback script behavior rehearsed via isolated paths and a stub systemctl: active job blocked, original release pointer/config/units restored, disabled/inactive timer preserved, real installed files unchanged. This is not actual deployment or a production rollback. No real HYBRID/ASR-recovery full-title proof, publish-path change or live service activation. Next prepare separate release/rollback plan and explicit deployment approval; test a representative larger HYBRID with actual source adapters before claiming full rollout readiness.


## 2026-11-28 — S11-MVP001 Codex-only real-title timeout and speaker checkpoint

Canonical design: Stage11 v2.3.0, 4bef3cb. See the Stage11 ACTIVE_WORK
checkpoint for the complete status breakdown. SNOS-377 Whisper 246 groups;
14 canonical source receipts retained, call 15 timed out at 180 seconds.
A no-model continuation check validated those receipts and split the failed
request; no continuation executed. No pyannote transmitted evidence in the
tested path; all 246 groups UNKNOWN. Local candidate 237cf8323e30056bff3f05d95a56f0f1068cd917
adds source-bound optional anonymous hints through JA Master to the primary
Codex prompt, not actual diarization execution or final SRT quality proof.
No new Whisper, pyannote or Codex calls, publication, or production changes
were performed as part of this follow-up. Do not upgrade quality status or
reuse old receipts with changed speaker inputs.


## 2026-11-28 — S11-MVP001 GPU speaker diagnostic (no deployment)

The subsequent approved 60-second isolated SNOS-377 test ran local pyannote
on VM122 GPU and matched detection intervals to the existing Whisper timeline.
GPU execution PASS: 2.89 s model load plus inference, 2,008 MiB peak
PyTorch reservation, 4,875 MiB free before/after with existing GPU jobs
unchanged. Two anonymous speakers detected; one of 19 baseline cues
contained overlap, ten had insufficient speaker evidence. The automated
pipeline and final JA/KO SRT quality are not certified by this diagnostic.
No new Codex, production changes or publication. Reuse bound evidence for
offline V2-C/JA Master and line-break verification; do not rerun gratuitously.

Offline receipt replay passed V2-C time linkage. Three weak false-confidence
hints are now excluded from primary translation in local candidate 97ac4df;
all 19 diagnostic projections match the receipt, with 10 UNKNOWN retained.
83 candidate tests and V2-C/V2-D smoke passed. No new inference or rollout.

## 2026-11-28 — Stage11 speaker-context and Korean SRT offline follow-up

Validated 246 JA Master cues from existing SNOS-377 source and timings
with deterministic JA structural fixtures. On the 19 real-timing sample
cues, 10 UNKNOWN and one multi-label cue were retained. Sixteen overlapping
review windows and one targeted repair carried bound anonymous hints in
offline tests with synthetic Korean text. Candidate 92e64c5 also preserves
one safe line break through primary Codex validation, coherence repair and
SRT serialization; no real translation or speaker-quality PASS is implied.
85 candidate tests plus V2-D offline smoke passed; no deployment.

## 2026-11-28 — Stage11 opt-in GPU speaker provider

Candidate 97adbde5ee69c8930827471382da42e3c876e16a wires the default-off bounded pyannote provider through
the private title and queue entry points. One automatically selected window (up
to 60 seconds) uses source-bound PCM on VM122 only; the GPU admission gate
requires 4,096 MiB free, and fails without CPU fallback or service changes.
Standard overlapping turns are preserved; exclusive turns are validated but
never force attribution. The exact old SNOS-377 receipt replay passed (18
speaker turns); the fixture queue invoked the provider once automatically and
carried the anonymous hints into translation and review. 89 tests and V2-D
smoke passed. No new inference or deploy; this is bounded coverage, not
whole-title speaker coverage or a real subtitle quality PASS.

## 2026-11-28 — Stage11 live bounded speaker provider validation

The approved private source path used actual SNOS-377 media, automatically
invoked the opt-in VM122 GPU provider once, and reused the exact prior Whisper
baseline. It reproduced the same PCM hash and 18 standard diarization intervals
from two anonymous speakers. The result bound into the 246-group V2-C plan.
Provider wall time was 88.57 seconds including NAS staging, decode, internal
transfer, model launch and cleanup; the earlier 2.89 seconds measured model
loading/inference only. Temporary media cleanup passed. No new Whisper or
Codex call, no production-queue write or deployment. This PASS is for the
bounded automatic provider path only; full-title coverage and real end-to-end
subtitle quality remain INCOMPLETE. Avoid restaging full media solely for
speaker evidence in the production design.

## 2026-11-28 — Stage11 reuse of the staged Whisper source

Isolated candidate 399f58289a15a4372b157d2f3962dc5721c45490 extracts the bounded speaker PCM from the
same already-staged media before Whisper cleanup. The normal candidate path
starts GPU diarization only after the bounded Whisper session has ended and
the media copy has been cleaned, using exact baseline-bound in-memory PCM.
The separate copy remains only for a diagnostic using a precomputed Whisper
baseline without staged media. Offline source-entry test verified one source
copy, one capture, cleanup before GPU and exact ASR identity; 90 candidate
tests and full-title-ASR smoke passed. No real model or operating changes in
this step; speedup is not a new real measurement. Full-title diarization and
real JA/KO end-to-end quality remain unverified.

## 2026-11-28 — Stage11 full speech-timeline coverage plan (offline only)

Isolated candidate 448c771feeb49602495497594d16024feaddc06f adds a bounded coverage planner and receipt
assembler without enabling any new inference. Verified all 246 existing
SNOS-377 Whisper cue intervals have exact, non-duplicated core coverage
across 51 windows; three cues straddle cores. Each model input is at most
60 seconds including context, total input 3,006 seconds. This covers known
Whisper speech intervals, not proof of untranscribed speech coverage.
Overlapping analysis context is not double-counted. Missing, extra,
misbound or malformed receipts fail closed; anonymous labels are local
to each window and must not be interpreted as speaker changes across
windows. 92 candidate tests passed; no audio read, new model call,
production edit or publication. Next: implement a one-pass source spool,
bounded execution using the already verified GPU path, and explicit
cross-window uncertainty before an authorized whole-title live test.

Offline follow-up: candidate 1586206c1d6a474aa0a933857b94ab5f17999380 spools exact, hashed window PCM from one continuous source-bound decoder pass into private files. Tests verify byte-exact overlapping spans, truncation and continuity rejection, and mode 0600. 93 candidate tests passed. This is not yet wired to multi-window GPU execution; no actual media, model or production actions.

## 2026-11-28 — Stage11 serial GPU whole speech candidate

Candidate 5ded32a73b43ee04e4c3feb8530a91ed0c095aef wires the default-off whole-speech provider. It
uses a private disk-checked spool, serial verified window transfers, a
20-minute overall deadline and up to 118 seconds per call. A worker error
or missing/invalid receipt stops the run; temporary PCM is cleaned and
partial evidence does not advance. Window-qualified tags are not global
speaker IDs, and ambiguous boundary-spanning hints are withheld from
translation and coherence review. Actual SNOS-377 Whisper timings with
synthetic PCM and mocked receipts exercised all 51 scheduled windows in
order; stop/cleanup, invalid PCM and deadline tests passed. 96 tests and
V2-D offline smoke PASS. No actual audio, GPU/Whisper/Codex execution,
deployment or publish. A live whole-speech GPU-only validation needs
explicit scope approval before starting; actual JA/KO quality is unverified.

## 2026-11-28 — Stage11 isolated actual whole known-speech GPU PASS

The single approved SNOS-377 run on candidate 5ded32a ran 51/51 planned
known-speech windows, reusing 246 existing Whisper cues. Source staging
55.23 s, PCM 44.82 s, serial GPU worker phase 309.01 s, total 409.38 s;
temporary media and PCM cleanup passed. 888 acoustic intervals were
observed across the 51 analysis windows, not 888 speakers; identities
remain window-local. Acoustic overlap evidence by cue: 180 single-tag,
12 multiple-tag, 51 no qualifying tag, 3 ambiguous across boundaries.
These are projection counts, not attribution accuracy. No new Whisper,
Codex, external data transfer, release, or production changes. Actual
Japanese/Korean subtitle quality and deployment readiness are not
verified by this GPU result. Reuse the private, bound speaker evidence
for subsequent candidate checks; do not rerun unnecessarily.

## 2026-11-28 — Stage11 real scoped-speaker JA prompt-size preflight

No-model, no-media replay of the exact 246-cue baseline and private 888-turn
GPU evidence first exposed three source groups oversized even on their own
(max 7,422 bytes, hard bound 6,200; planning stopped). Isolated candidate
de99b8d00b8ac991d7da44bfa6d2278deca88cca interns repeated speaker turn references in the keyed Codex
request, retains acoustic labels/temporal overlaps, and still binds the
full original evidence in the batch fingerprint. No-scoped-speaker request
bytes and historical receipt path are unchanged. Scoped packing now uses
a 5,400-byte planning ceiling and produced 50 requests for all 246 groups
in order (max 5,383 bytes; max single group 5,172). This is a byte budget
check, not a live timeout guarantee. 97 candidate tests and V2-D smoke
passed; no new GPU/Whisper/Codex, external transfer or deployment.
Next: validate source continuation and downstream total call headroom
before an approved live Codex-only quality trial.

## 2026-11-28 — Stage11 offline end-to-end budget and timeout recovery

Using the exact 246 real Whisper cues and scoped GPU evidence on local
candidate de99b8d, a strict isolated run with synthetic model replies
produced both private SRTs. Observed 77 mock requests: 50 JA adjudication,
8 primary translation, 1 joined scan, 1 repair, and 17 source reviews.
This is observed fixture demand, not a worst-case or quality guarantee.

A second offline path injected a timeout at source request 15. The validator
reverified the first 14 complete receipts, split only the failed 7-or-fewer
group batch, and called the mock only for the 37 remaining leaves. The
result covered all 246 groups exactly through 51 accepted leaves. This
proves explicit source continuation in isolation, not unattended operational
retry or a guarantee that live calls stay under the wall limit. No model,
external data transfer, live queue activity or deployment took place.

