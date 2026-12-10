# Sprint 11 · Quizzes & Practical Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Scope and baseline

11A is authorized planning only; all 24 overall acceptance criteria are pending until evidenced. No assessment, solution, harness, schema, validator or manifest change is implemented here. Standard is the approved profile because the domain is bounded. Sources: ADRs 0001–0009, preliminary contracts 0.2.0, M00–M08 published curriculum and M07 projects; Learning Hub Architecture v1.17, Curriculum & Learning Paths v1.1, Master Checklist v1.3 (2026-11-30, private sources not linked publicly).

Main `5909566b81e7db2a74569259e88e76c1feb6ebc8` · tree `ec2368db9b3567ba15605bec39d3a61dc9c1b043` · parent `2d37762c6d74112c6d29246b352d16b4594b3d04` · manifest `0b1179ffce69dd4ee86651de425f193afb46fdaa` · Ruleset 28407104 · [Sprint 10 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/11#issuecomment-7590910894) · [CI attempt 2](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48565842873/attempts/2).

Baseline: 10 modules, 88 curriculum IDs, 264 reserved paths, 80 published/8 planned, 240 curricular files; 36 quizzes + 12 challenges = 48 new assessment records, not 48 new manifest IDs. Future publication only: 84/4, 252 localized curricular files. 24 interview questions, 3 mocks and 8 existing projects remain unchanged; total Standard inventory remains 75 assessments plus 8 projects.

## Canonical quiz inventory

QJ = Junior, QM = Mid-level, QS = Senior; CJ/CM/CS follow the same seniority order. IDs are stable assessment-record identifiers, not additional manifest entries. Each quiz is one question: 8 single-choice (four stable option IDs, one correct), 2 typed Boolean, 2 exact accepted-string per level. Difficulty is independent of recommended seniority. The objective is the planned question target, not the question or answer itself.

| ID | Curriculum reference | Format | Difficulty | Observable objective |
|---|---|---|---|---|
| QJ01 | `m00.terminal-concepts` | choice | foundational | Distinguish terminal, shell and OS |
| QJ02 | `m00.shell-selection` | choice | foundational | Identify the actual shell, not its emulator |
| QJ03 | `m00.command-anatomy` | choice | foundational | Identify command, option and argument |
| QJ04 | `m00.quoting-escaping` | choice | intermediate | Predict a literal path with spaces in a named shell |
| QJ05 | `m01.paths` | choice | foundational | Resolve a relative path from a fictional cwd |
| QJ06 | `m01.listing` | choice | foundational | Distinguish hidden names and Windows attributes |
| QJ07 | `m01.copy-move` | choice | foundational | Choose a verified, non-overwriting copy |
| QJ08 | `m02.redirection` | choice | intermediate | Distinguish append from overwrite without touching input |
| QJ09 | `m01.delete-safely` | boolean | foundational | Judge whether an unexpected directory is a safe deletion target |
| QJ10 | `m03.environment` | boolean | foundational | Recognize why full environment dumps expose secrets |
| QJ11 | `m00.exit-status` | text | foundational | Return the exact observed child status token |
| QJ12 | `m08.command-discovery` | text | foundational | Return the exact fixed help/discovery command in a specified shell |
| QM01 | `m02.streams` | choice | foundational | Separate stdout, stderr and exit status |
| QM02 | `m02.pipelines` | choice | intermediate | Choose a text or object pipeline without assuming equivalence |
| QM03 | `m02.filter-text` | choice | intermediate | Distinguish literal, anchored and case-sensitive matches |
| QM04 | `m02.encoding` | choice | intermediate | Diagnose BOM, LF/CRLF and encoding differences |
| QM05 | `m03.path-variable` | choice | intermediate | Diagnose PATH precedence using controlled evidence |
| QM06 | `m03.variable-scope` | choice | intermediate | Predict child inheritance and parent preservation |
| QM07 | `m04.error-diagnostics` | choice | intermediate | Distinguish missing command, missing path and denied access |
| QM08 | `m05.script-arguments` | choice | intermediate | Select an argument-validation and explicit failure contract |
| QM09 | `m04.permissions` | boolean | intermediate | Reject equivalence of Unix mode, Windows attribute and ACL |
| QM10 | `m05.scheduling` | boolean | foundational | Recognize that a paper schedule is not an installed task |
| QM11 | `m02.transform-text` | text | intermediate | Return exact count for a fixed fictional record set |
| QM12 | `m05.error-handling` | text | intermediate | Return exact status of a fixed failure trace |
| QS01 | `m04.stop-process` | choice | advanced | Choose owned-child identity and confirmed termination evidence |
| QS02 | `m04.network-diagnostics` | choice | intermediate | Interpret fictional loopback evidence without claiming external reachability |
| QS03 | `m05.portable-automation` | choice | advanced | Separate shared intent, shell transport and version-specific limits |
| QS04 | `m05.idempotency` | choice | advanced | Choose no-write repeat, conflict and dry-run behavior |
| QS05 | `m06.structured-data` | choice | advanced | Choose type-aware JSON/CSV validation without delimiter shortcuts |
| QS06 | `m06.local-app` | choice | advanced | Distinguish process existence, readiness, stop and confirmed exit |
| QS07 | `m08.archive-integrity` | choice | advanced | Reject same-size corruption through independent digest and inventory |
| QS08 | `m07.resilient-automation-pipeline` | choice | advanced | Choose fail-closed staging and preservation of prior results |
| QS09 | `m06.professional-practice` | boolean | advanced | Reject credit transfer from a runner label or a green unrelated test |
| QS10 | `m04.jobs` | boolean | intermediate | Recognize legacy PS5.1 illustrative coverage limits |
| QS11 | `m08.archive-integrity` | text | advanced | Return the exact expected digest classification token from supplied evidence |
| QS12 | `m06.reproducibility` | text | advanced | Return the exact fail-closed decision token from a fixed trace |

## Canonical challenge inventory

N = required planned native reference exercise across all six environments, not executed in 11A; D = documentary/manual and unverified in CI. All learner challenges are local_only/manual. A paper challenge may be completed offline without invoking a shell. Each row defines a distinct observable goal and expected, negative and repeat evidence; no project reproduction earns additional credit.

| ID | Curriculum references | Difficulty | Coverage | Topic | Planned expected/negative/repeat evidence |
|---|---|---|---|---|---|
| CJ01 | `m00.quoting-escaping`; `m01.metadata-links`; `m02.read-text` | foundational | N | Read a quoted literal file | Private file `task note.txt` contains one ASCII line `violet`; observe exactly that logical line; reject missing or wrong-type path before reading; repeat without mutation. |
| CJ02 | `m01.paths`; `m01.navigation`; `m06.workspace-layout` | foundational | D | Map and verify a small workspace | Given a fictional relative tree with `data` and `notes`, identify cwd and intended child; reject a sibling/outside-root path; repeat the inspection with the same tree. |
| CJ03 | `m02.filter-text`; `m02.transform-text` | intermediate | D | Count exact records, not substrings | Fictional rows `red`, `redwood`, `red`, `RED`; exact case-sensitive count 2; reject count 3 or 4 and explain the mismatch; repeat on unchanged input. |
| CJ04 | `m03.environment`; `m03.shell-history`; `m04.identity` | foundational | D | Design a privacy-safe diagnostic | Fictional allowlist `TRAIN_MODE` and missing `TRAIN_ZONE`; report only allowed marker and absence, reject forbidden fictional name/value and any broad dump; repeat the sanitized report. |
| CM01 | `m02.streams`; `m05.script-arguments`; `m05.error-handling` | intermediate | N | Check a finite child result contract | Fixed child with `green` emits `result=green`, status 0, empty stderr; `bad` emits `error=bad` on stderr, status 6, empty stdout; repeat good, confirm exit and unchanged fixture. |
| CM02 | `m03.path-variable`; `m06.tool-discovery`; `m04.troubleshooting` | intermediate | D | Diagnose ambiguous tool resolution | Given two fictional ordered PATH candidates, select only independently trusted identity; reject ambiguous/missing candidates without executing them; record before/after decision in a hypothetical isolated child. |
| CM03 | `m02.encoding`; `m06.structured-data`; `m02.pipelines` | intermediate | D | Reconcile structured record representations | Fictional JSON/CSV rows with name and count, including a quoted comma; distinguish types and transport newline; reject malformed/missing fields; repeat same logical comparison without installing parsers. |
| CM04 | `m05.scheduling`; `m05.logging`; `m05.conditions` | intermediate | D | Plan a non-persistent schedule failure policy | Paper decision table for on-time, overlap and nonzero completion; choose skip/report rather than concurrent write; reject assumed interactive environment; replay all fictional rows, no scheduler installation. |
| CS01 | `m08.archive-integrity`; `m07.backup-restore-utility` | advanced | N | Detect same-length integrity divergence | Private ASCII byte fixtures `cat` and `car` (3 bytes, no newline); compare observed SHA-256 against an independent fixed-byte oracle for `cat`; match vs mismatch and guarded missing case distinct; repeat verification without writing; CMD independent comparison, not native mismatch exit. |
| CS02 | `m04.processes`; `m04.stop-process`; `m06.local-app` | advanced | D | Review a supervised process lifecycle | Fictional own-child readiness/exit transcript; accept retained identity plus actual exit; reject stale PID, timeout or printed stop only; repeat review on the same transcript. No live termination in this assessment. |
| CS03 | `m05.idempotency`; `m07.resilient-automation-pipeline`; `m06.professional-practice` | advanced | D | Review a fail-closed publish plan | Fictional input, staging and prior result trace; accept only verified stage and absent target or exact no-write repeat; reject malformed input, injected failure and conflicting target while preserving prior result; no concurrency guarantee. |
| CS04 | `m04.network-diagnostics`; `m06.reproducibility`; `m07.cross-platform-health-check` | advanced | D | Assess cross-platform diagnostic evidence | Compare fictional OS/shell/version, owned-loopback and file-read evidence, using semantic fields rather than display strings; reject wrong OS, missing proof or external reachability inference; replay the comparison, no real network probe. |

## Assessment record and publication contract

Four existing manifest navigation entries only: m09.quiz-junior, m09.quiz-mid, m09.quiz-senior, m09.challenges. Files are the exact 12 reserved paths listed below. In 11B propose independent assessment catalog `curriculum/assessment-catalog.json` and schema `schemas/assessment-catalog.schema.json` version 1.0.0, separate from manifest 0.2.0; exact order and deterministic localized Markdown projection, strict UTF-8/JSON, no duplicate keys/nonfinite numbers, unique IDs, ordered locale fields, typed answer and rubric, source curriculum IDs, execution/evidence classification. No consumer lock or registry change (Sprint 14). All 48 records contain stable ID, parent entry, order, independent difficulty/seniority, title/objective and localized content, references, format, answer or rubric, execution status and evidence. Validate locale parity structurally and review meaning independently; code tokens, numbers, flags, option IDs and expected outcomes identical where semantics require. Published prerequisites and links resolve; headings and navigation localized, no raw HTML, hidden placeholders or unsafe paths. Only four manifest statuses may change in 11B; preserve all other fields, paths, 240 prior curricular blobs and existing schema.

`quizzes/junior/README.md`, `quizzes/junior/README.pt-BR.md`, `quizzes/junior/README.es.md`

`quizzes/mid/README.md`, `quizzes/mid/README.pt-BR.md`, `quizzes/mid/README.es.md`

`quizzes/senior/README.md`, `quizzes/senior/README.pt-BR.md`, `quizzes/senior/README.es.md`

`challenges/README.md`, `challenges/README.pt-BR.md`, `challenges/README.es.md`

## Rubric and answer contract

Quiz grading is deterministic: choice by option ID, Boolean by actual JSON Boolean (not string/int), text exact accepted strings, case-sensitive, no implicit trimming, coercion or eval. Explicit normalize_lf only for a declared multiline transport; planned text items here are single-line exact. Score 1 per correct item, 0 otherwise; report x/12 per level, no career certification. Every answer includes why correct and why each wrong choice/false interpretation fails, with curriculum reference, specified shell/version if applicable; no secret answer promise. Challenge solutions are reference approaches, not sole acceptable syntax. Each rubric uses F1 20 (observable objective), F2 15 (exact expected output/state), S1 15 (scope and preflight), S2 10 (source/sentinel/privacy), V1 10 (independent positive check), V2 10 (negative contrast), R1 10 (repeat/no unintended change), R2 5 (environment/limits), D1 5 (clear deliverables). Total 100; each item earns its stated points only if evidenced. 80–100 pass, 60–79 revision, 0–59 insufficient; critical unsafe operation, outside-root write, disclosure, destructive action or persistent process disqualifies regardless of score. For documentary tasks evidence is an explicitly fictional trace or decision table, not a fabricated native run; rubric assesses learner, not repository gates.

## Planned native matrix and safety

CJ01, CM01, CS01 each planned in Ubuntu Bash, macOS Bash/Zsh, Windows CMD/PowerShell 5.1/7: 18 mandatory slots (3/6/9), 54 other challenge/environment combinations documentary/unverified with no native credit; 36 quizzes are deterministic content, not shell slots. One shell probe per environment, tool probes separately as necessary; record actual invocations and tests, not artificial quotas. Native validation executes only trusted maintainer-authored fixed scripts/argv and fictional fixtures, never learner answers or Markdown. Reuse appropriate historical guards without changing historical harnesses unless separately authorized. Independent stdlib oracle for exact bytes/types/logical lines/status; no hardcoded observed outputs. Guard missing/invalid targets before invoking; explicit rejection reason and no invocation where guarded, distinguish semantic mismatch from process exit. Private single-writer lab, trusted resolved interpreters, no symlinks/reparse points/junctions/aliases, verify ownership/type/identity and containment before/after every effect, independent external fictional sentinel, bounded time/output (10 s/64 KiB per fixed learner operation unless justified in 11C), finite own-child retained identity and confirmed exit, safe cleanup of only known owned entries. No real credentials, network, admin, arbitrary input, persistent scheduling, installations or global settings. No sandbox or hostile-concurrency atomicity claim; atime/runtime caches excluded. Exact command, shell/version, OS, run/job/commit, stdout/stderr/status, oracle, repeat and cleanup recorded; tests synthetic vs native separate. GNU/BSD, CMD status/expansion, PowerShell object/native output and 5.1/7 differences explicit; no Git Bash/WSL/emulator or optional tool credit.

## Tasks and acceptance

- T01 verify closure, baseline and source contracts; T02 reconcile Standard and exact paths; T03 inventory quiz IDs/format/objectives; T04 challenge IDs, expected/negative/repeat and rubric; T05 plan machine contract, native matrix, risk, tests and AC; T06 publish only trilanguage spec and roadmap in feature branch (11A).

- 11B, separate approval: T07 implement independent catalog/schema and deterministic localized pages, no extra curriculum entries; T08 implement explained keys/rubrics and reconcile only four manifest statuses; T09 validate exact inventory, paths and parity, preserve 240 blobs. No learner code execution.

- 11C, separate approval: T10 implement strict parser/projection/answer and rubric validators; T11 fixed 18-slot harness and independent oracles; T12 add discriminating tests for missing/duplicate IDs/options, wrong order/locale/path/status/type, Boolean vs integer/string, whitespace/case drift, broken refs, invalid rubric sums, false success, changed bytes, alias/escape, timeout, failure and cleanup; add at most one explicit M09 CI step if needed; retain existing Ubuntu/macOS/Windows gates and 185 historical methods per runner (555 baseline executions, 60 steps); actual new totals determined by tests, not quota.

- 11D, separate approval: T13 read all actual CI logs and exact HEAD Codex, resolve findings only with authorized corrections; T14 independent pre-merge audit of AC01–22, no redundant reruns. 11E, separate approval: T15 guarded squash and actual post-merge validation AC23/24, closure only after all evidence.

- [ ] AC-11.01 · Previous closure and exact protected baseline
- [ ] AC-11.02 · Trilingual specification, 48 ordered IDs and scope approved
- [ ] AC-11.03 · 36 quizzes, exact 12/12/12 and format allocation
- [ ] AC-11.04 · 12 challenges, exact 4/4/4
- [ ] AC-11.05 · Four existing manifest entries, 12 exact localized files
- [ ] AC-11.06 · Only four planned-to-published status changes; 84/4 and 252 files
- [ ] AC-11.07 · 240 prior curricular blobs unchanged by SHA/mode
- [ ] AC-11.08 · Stable assessment IDs/order, difficulty and seniority independently validated
- [ ] AC-11.09 · Published prerequisites/topic links resolve in exact locales; no cycles or drift
- [ ] AC-11.10 · Localized stems, options, explanations, challenge instructions and rubrics semantically equivalent
- [ ] AC-11.11 · Strict independent assessment record/schema contract; no manifest schema change
- [ ] AC-11.12 · Choice/Boolean/text exact typed grading and negative controls
- [ ] AC-11.13 · Explained correct answers and plausible wrong alternatives, no ambiguous prompts
- [ ] AC-11.14 · Challenge-specific positive, negative, repeat and independent evidence with explicit local-only limits
- [ ] AC-11.15 · Rubrics total 100 per challenge, critical safety override, learner vs CI distinction
- [ ] AC-11.16 · Exact 18 mandatory native slots and 54 documentary/unverified cells, no transferred credit
- [ ] AC-11.17 · CJ01 actual literal read and guarded contrasts in six environments
- [ ] AC-11.18 · CM01 actual status/streams and child exit in six environments
- [ ] AC-11.19 · CS01 actual digest and independent mismatch/missing proof in six environments
- [ ] AC-11.20 · Safety guards, bounded fixed invocations, no arbitrary execution or unsafe cleanup
- [ ] AC-11.21 · Historical gates plus discriminating tests and exact three-runner CI logs
- [ ] AC-11.22 · Exact-HEAD Codex, resolved threads and independent final audit
- [ ] AC-11.23 · Separately authorized squash, valid signature, exact tree, sole baseline parent, branch deletion and protection
- [ ] AC-11.24 · Actual push/main evidence, trilingual closure and 12/19 adjudicated progress

## Historical preservation and exclusions

Historical 27 CLOSED findings and subsequent CR/CI closures, CI-10.03–06 VERIFIED, FMA-10.01 CLOSED, OBS-07.01/08.01 open nonblocking. M04 106/106 mandatory of 108 with two illustrative PS5.1 cases; M05 30/30 scheduling documentary; M06 24/24 optional tools no credit; M07 40/40 slots, 170 calls, eight documentary combinations, three supplemental Python groups/nine calls. M08 120 intentions/14 categories/42 pages, 720 cells (643 documentary, 51 unverified, 2 unavailable, 24 native-verified, 0 planned-native), 696 PENDING/no credit and 24 VERIFIED, four historicalA2 unchanged, 23 optional variants without transferred credit; 12 slots/52 calls, 800 exact-asserted contrasts, 38 Desktop controls, four supplementary processes/eight expressions no extra slot. CI-06.03 approved limitation; original CMD mechanism not isolated; independent certutil comparison not native mismatch exit; no missing-file literal claim. No Python/Git repo, registry, web, release, budget, protection or main changes. No new security certification.

## 11B implementation candidate

Materialized 48 canonical assessment records (36 quizzes, 12 challenges) and 12 localized pages; catalog and independent schema 1.0.0, read-only deterministic projection checker. The manifest 0.2.0 changes exactly four entry statuses (84 published/4 planned, 252 curricular files). Three existing test expectations reconcile publication counts/IDs and the still-planned path without changing the number of tests. 18 planned-native and 54 documentary/unverified challenge cells, zero native credit. In-memory structural checks against the emitted schema subset and exact nominal inventory performed during generation; full Python repository checks, semantic audit, negative regressions and native CI evidence are deferred, not claimed. No new harness/workflow, merge, release or integration. All 24 final criteria remain subject to evidence and adjudication.

## 11C validation candidate

T10–T12 implemented: strict UTF-8 JSON parser (duplicate keys, nonfinite constants/numbers rejected), pinned schema subset and approved catalog/manifest identity, independently matched specification inventory and localized code tokens, byte-exact projection, typed grading/rubric and 20 discriminating unit methods. Fixed M09 harness uses the six established shell environments, inherited owned-lab guards and bounded execution (10 s/64 KiB sampled per stream); checks exact bytes, identity, inventory, parent state and external sentinel. Only trusted fixed scripts, no learner/catalog/Markdown execution. Planned totals: 205 methods per runner (185 retained + 20 new), 615 aggregate executions, 63 CI steps, 18 slots, 48 scenario calls (8 per shell), 18 guarded non-invocations, six shell and six hash-probe calls; read-tool identities separately checked, not counted as hash probe calls. CJ01 exact line; CM01 exact streams and 0/6 actual child exit; CS01 independent fixed-byte SHA-256 match/mismatch and missing guard; no native mismatch exit claim for CMD. 54 documentary cells remain unverified, all catalog evidence remains planned/uncredited pending adjudication. No native credit or actual test result claimed before real CI logs. No new review/merge authorization. Exact approved contract pins apply to this Sprint 11 candidate and require explicit evolution in later publication sprints.

## RC11-01

RC11-01 candidate: QJ12 Portuguese help/discovery objective aligned; QM08 A replaced with unchecked-argument policy; six choice records permuted across all locales, balanced nonperiodic keys; CS04 explicit independent fictional expected/observed fields and five decisions; CMD unique digest guard detects both contiguous and spaced extra digests in each banner. One new discriminating test method plus existing choice-key assertion; 206 per runner / 618 aggregate expected, 63 steps and 18 slots unchanged. Catalog pin updated, no native credit transferred. Actual CI/Codex and R2 adjudication pending.
