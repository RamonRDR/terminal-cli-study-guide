# Sprint 12 · Technical Interview Questions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Scope and baseline

12A is specification only. Standard remains the approved profile (24 open technical questions, eight per recommended seniority; no automatic grading). The normative manifest reserves ONE entry `m09.technical-questions` with THREE localized pages, not nine. Each page will contain three ordered seniority sections, yielding nine localized sections, 72 question occurrences, 24 canonical records. Do not create per-level manifest entries or files. The three mock entries and nine mock paths remain reserved for Sprint 13. All 24 acceptance criteria await final evidence.

Sources consulted: ADRs 0001–0009, foundation contracts 0.2.0, M00–M08 specifications, Sprint 11 specification and exact manifest; Learning Hub Architecture v1.17, Curriculum & Learning Paths v1.1 and Master Checklist v1.3 (internal, no private links).

Main `6edbf85703e6a05c0c773ef5c874984b39cec933` · tree `ba14c474f6c1e9d3af204861623cae0fce1885d5` · parent `5909566b81e7db2a74569259e88e76c1feb6ebc8` · Ruleset 28407104 · [Sprint 11 / PR #12](https://github.com/RamonRDR/terminal-cli-study-guide/pull/12#issuecomment-7633595905) · [CI push/main](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48866084130).

Current: 10 modules/88 IDs/264 paths, 84 published/4 planned, 252 curriculum files, 240 M00–M08 and 12 M09 prior pages. Preserve 48 prior assessments (36/12), eight projects, 54 documentary cells and 18 planned-native catalog cells without automatic credit. Target after 12B only: 85 published/3 planned, 255 files, 72 materialized assessment records (48+24), final target 75 with Sprint 13. Manifest 0.2.0 and Standard unchanged; three mocks remain absent.

`interviews/questions/README.md` · `interviews/questions/README.pt-BR.md` · `interviews/questions/README.es.md`

## Nominal inventory

TJ/TM/TS are new assessment-record IDs (not manifest IDs); global orders 1–24, eight per level. Difficulty is an independent field (`foundational`, `intermediate`, `advanced`). These are design targets and model-answer outlines, not published questions. Each row gives the required technical content, a discriminating misconception and one follow-up; 12B expands these into a self-contained stem, model answer and item-specific evaluation anchors. Follow-ups do not count as new records.

### Junior

| ID | Difficulty | Source IDs | Observable target | Model-answer anchors | Common error | Follow-up |
|---|---|---|---|---|---|---|
| TJ01 | foundational | `m00.terminal-concepts`; `m00.shell-selection` | Explain which layer interprets a command in a terminal window | Terminal handles interaction; shell parses and launches; OS provides process and filesystem services | Infer the shell from the window title | How would you establish the actual interpreter and version? |
| TJ02 | intermediate | `m00.command-anatomy`; `m00.quoting-escaping` | Explain how to preserve one literal argument containing spaces | Name interpreter; distinguish its parsing from program arguments; verify received argument rather than visual command text | Assume quoting rules are universal | What changes when another shell transports the argument? |
| TJ03 | foundational | `m01.paths`; `m01.navigation` | Explain why a relative path works in one session but not another | Resolve relative to actual working directory; distinguish absolute paths and platform conventions; inspect intended target before effects | Assume script directory is always cwd | How would you reproduce the issue without moving personal files? |
| TJ04 | foundational | `m01.copy-move`; `m01.delete-safely`; `m01.metadata-links` | Explain a safe plan for an unexpected destination in a disposable workspace | Inspect literal target and type; reject links, outside-root and occupied destinations; preserve original and verify result before cleanup | Use recursive deletion to clear an unexpected target | What if the target is a directory instead of a regular file? |
| TJ05 | foundational | `m00.exit-status`; `m02.streams` | Explain why printed success is not a complete success contract | Separate stdout, stderr and exit status; capture actual status at the correct boundary; verify expected output or state independently | Treat a printed success token or empty stderr as proof | How would you diagnose an expected nonzero status? |
| TJ06 | foundational | `m03.environment`; `m03.shell-history` | Explain how to report a missing configuration marker without exposing secrets | Use a fictional named allowlist; distinguish absent from empty; report only permitted sanitized facts, not environment/history dumps | Copy all environment variables into a ticket | What should be recorded if a marker is absent? |
| TJ07 | foundational | `m04.permissions`; `m04.identity` | Explain how to approach an access-denied error | Identify actual user and target; inspect relevant permission model without changes; choose least-privilege authorized remedy or stop | Run as administrator by default | Why is a Windows attribute not an ACL or Unix mode? |
| TJ08 | intermediate | `m00.help-discovery`; `m06.tool-discovery`; `m08.command-discovery` | Explain discovery versus trusted tool identity | Identify actual shell and command kind; discover candidate path and version; independently establish trusted identity or stop on ambiguity | Assume matching name or version proves trust | What evidence is missing when a tool is an alias? |

### Mid-level

| ID | Difficulty | Source IDs | Observable target | Model-answer anchors | Common error | Follow-up |
|---|---|---|---|---|---|---|
| TM01 | intermediate | `m02.pipelines`; `m02.filter-text`; `m08.streams-pipelines` | Diagnose a pipeline that changes behavior between text and object shells | Identify producer and consumer types; choose explicit property or literal text predicate; check record count and both status/stream contracts | Treat formatted display as structured data | How would you detect a false match caused by a substring? |
| TM02 | intermediate | `m02.encoding`; `m02.read-text` | Diagnose two visually equal files with different bytes | Inspect explicit encoding and BOM; separate logical records from LF/CRLF and final newline; compare bytes when byte integrity is the requirement | Normalize silently before an integrity check | When is normalization an explicitly valid transport choice? |
| TM03 | intermediate | `m03.path-variable`; `m03.aliases`; `m06.tool-discovery` | Diagnose a wrong executable selected by a name | Identify precedence including aliases/functions; compare resolved candidate to independently expected identity; isolate a child change and recheck without global PATH edit | Prepend an unknown directory globally | How would a fully qualified path change the diagnosis? |
| TM04 | foundational | `m03.variable-scope`; `m03.environment-diagnostics` | Explain parent versus child environment with a fictional marker | Child inherits exported environment at creation; local child changes do not update parent automatically; compare allowed marker in parent and independent child | Assume every shell variable is exported or child writes parent state | How would an independently launched session differ? |
| TM05 | intermediate | `m05.script-arguments`; `m05.conditions` | Design an argument rejection contract before side effects | Validate count, literal values and target scope; choose explicit invalid result/status before effects; give valid and invalid fictional cases | Evaluate untrusted argument as shell code | How would extra arguments or a missing path be rejected? |
| TM06 | intermediate | `m05.error-handling`; `m05.functions`; `m04.error-diagnostics` | Diagnose masked failure in a multi-step automation | Capture each required result before another operation overwrites status; stop or explicitly handle failed prerequisite; preserve original failure and verify cleanup separately | Report final successful cleanup as overall success | What would the outcome be if cleanup also fails? |
| TM07 | intermediate | `m05.logging`; `m06.reproducibility` | Design a useful sanitized failure report | Record scenario, interpreter/version and intended step; capture status and bounded relevant sanitized output; record independent expected/observed result and repeat plan | Log real credentials, full environment or unlimited output | What information is sufficient to reproduce without personal data? |
| TM08 | advanced | `m06.structured-data`; `m02.transform-text`; `m07.log-analyzer` | Compare JSON and CSV contracts for a report with quoted delimiters | Use appropriate structured parsing or a paper interpretation; distinguish numeric/string values and quoting/encoding; reject malformed or ambiguous records with independent expected fields | Split every CSV line on commas or compare display strings only | How would you distinguish numeric 2 from string 2 in JSON? |

### Senior

| ID | Difficulty | Source IDs | Observable target | Model-answer anchors | Common error | Follow-up |
|---|---|---|---|---|---|---|
| TS01 | advanced | `m04.stop-process`; `m06.local-app`; `m07.local-application-runner` | Review a fictional supervised local service lifecycle | Retain identity of owned finite child; distinguish started from ready and use explicit bounded readiness evidence; request safe stop and verify actual exit and owned cleanup | Kill a process by name or stale PID | What is the decision if readiness times out or identity changes? |
| TS02 | advanced | `m08.archive-integrity`; `m07.backup-restore-utility` | Review backup integrity evidence beyond successful hashing | Compare actual digest and inventory against independent expected bytes/records; distinguish successful calculation from semantic match; reject changed or missing target and preserve prior valid data | Treat same size or status zero as integrity proof | How can two equal-length files give a mismatch despite successful tool exits? |
| TS03 | advanced | `m05.idempotency`; `m07.resilient-automation-pipeline` | Design a fail-closed publication policy for a private single writer | Validate input and staged output independently; publish only authorized absent target or verified no-write repeat; on failure/conflict preserve prior result and report bounded cleanup without claiming hostile concurrency atomicity | Overwrite existing target after partial validation | What if an unexpected target appears between planning and publication? |
| TS04 | intermediate | `m04.network-diagnostics`; `m07.cross-platform-health-check` | Assess fictional loopback evidence versus external connectivity | Compare OS/shell/version, intended endpoint and exact payload/read evidence independently; distinguish local readiness from external access; hold unsupported conclusions without network probing | Infer internet access from successful loopback | What if the payload matches but platform identity differs? |
| TS05 | advanced | `m05.portable-automation`; `m08.scripting-control`; `m02.pipelines` | Defend a portable intent contract without identical syntax | Specify invariant semantic input/output/status; map shell-specific argument and stream transport including GNU/BSD and PS 5.1/7 limits; require exact environment evidence per claimed variant | Equate aliases, flags or runner labels with portable behavior | When should a variant remain documentary or unverified? |
| TS06 | advanced | `m06.reproducibility`; `m06.professional-practice`; `m08.developer-workflows` | Audit a claimed multi-platform CI result | Bind proof to commit/tree, actual OS/shell/version and command; distinguish unit/synthetic, native scenario and inherited records; verify negative contrast, state and repeat without transferring credit | Count skipped cases or an unrelated green check as native evidence | What if a runner is cancelled before assignment or a job is carried forward? |
| TS07 | intermediate | `m05.scheduling`; `m05.logging`; `m05.idempotency` | Defend a scheduling policy in a paper-only scenario | Specify noninteractive environment, timing and bounded failure reporting; reject overlap or require explicit safe serialization; preserve prior state and verify outcomes without installing any task | Assume interactive profiles or create persistent jobs | How should an overlap and a failed completion be reported? |
| TS08 | advanced | `m01.metadata-links`; `m04.identity`; `m06.professional-practice`; `m07.workspace-builder` | Review a proposed automation safety boundary | Define fictional owned workspace and trusted inputs; reject alias, reparse/link, outside-root, unexpected target and unnecessary privileges before effects; bound and verify actual state/cleanup and explicitly stop on ambiguity | Claim path string containment or a timeout creates a security sandbox | What would require a separate security design for hostile concurrent writers? |

## Planned record, publication and review contract

Independent interview catalog `curriculum/interview-catalog.json` and independent `schemas/interview-catalog.schema.json` version 1.0.0 proposed for 12B, separate from the frozen 48-record assessment catalog/schema. Root guideId/profile/locales/schemaVersion and ordered records; each record has id, entryId=`m09.technical-questions`, order, kind=`technical-interview`, format=`open`, independent difficulty/recommendedSeniority, localized title/objective/prompt/modelAnswer/commonErrors/followUp/evaluationAnchors, ordered published sourceIds, execution=`local_only`, assessment=`manual`, evidence=`documentary`, verified=false/nativeCredit=false. Localized fields require nonempty en/pt-BR/es, commonErrors at least one and evaluationAnchors four labeled dimensions; exact ordered inventory, strict UTF-8 JSON, duplicate/nonfinite rejection, no extra fields, schema subset documented. No exact-string grader or learner answer execution. Equivalent correct reasoning accepted. Page projection is deterministic UTF-8 with title, EN/PT-BR/ES links, manifest objectives/prerequisites, instructions, three seniority headings and 24 ordered IDs with stem, model answer, criteria, errors, follow-up, source links, evidence limits and final navigation; no raw HTML, hidden placeholders, unsafe paths or private links. Link exact locale, published sources only, no prerequisite cycles. Only one manifest status may change in 12B; no schema/version change. Existing `MANIFEST_BLOB` pin and affected curriculum tests will need controlled evolution for publication; do not repin the old catalog/schema or change old projections. Reuse strict_json, check_node, locale/path/graph/projection checks and existing stdlib tooling through small reviewed adapters where appropriate, not a duplicate general validator. Preserve 206 historical methods per runner; actual new method count justified by discrimination, no quota. Prefer existing CI step(s); at most one additional explicit interview contract step if necessary. No harness expansion or new external dependency.

## Human rubric and evidence matrix

Per item score four dimensions 0/1/2 each: C technical correctness (all three model anchors); J reasoning and trade-off (justify the choice and contrast the misconception); V verification/limits (appropriate independent expected vs observed evidence and scope); S safety and clear communication (least privilege, no unsupported claims, safe stop). Each dimension: 0 absent/wrong, 1 partial but correct, 2 complete and supported; 7–8 satisfactory, 5–6 revise, 0–4 insufficient. Critical unsafe recommendation, credential disclosure, arbitrary execution or fabricated native evidence overrides score to insufficient. Follow-up probes depth, not a compulsory additional score. Report per-item and per-level 0–64, no hiring/certification claim; no AI grading. In 12B specify four item-specific anchors linked to model answer, misconception, evidence and safety. Junior explains foundations, Mid-level diagnoses and justifies, Senior reviews trade-offs and limits; difficulty stays independent.

| Level | Records | Documentary/manual | New native slots | Native credit |
|---|---:|---:|---:|---:|
| Junior | 8 | 8 | 0 | 0 |
| Mid-level | 8 | 8 | 0 | 0 |
| Senior | 8 | 8 | 0 | 0 |
| Total | 24 | 24 | 0 | 0 |

All questions can be answered offline. Where a trace is useful, supply explicit fictional expected/observed fields, distinguish missing from empty, include negative counterexample and repeat decision; do not label it a real execution. Existing M00–M09 evidence may be cited with exact scope and limitations, not transferred. No new shell/tool probes or scenarios. No credential/real-data exposure, admin, installation, global state changes, live network, persistent scheduler, broad deletion, arbitrary learner/Markdown/catalog execution, simulator or AI interviewer. Any optional learner illustration only in disposable local workspace with fictional data, trusted interpreter and owned inputs; do not require Git/Python for learner. Private single writer, no hostile-concurrency guarantee or security sandbox. Preserve CMD `ver` plus executable metadata caveat, two PS5.1 illustrative cases, M05 schedule documentary, CI-06.03 approved limitation, OBS-07.01/08.01 nonblocking, no WSL/Git Bash/emulator credit.

## Tasks and gates

- 12A T01–T06: baseline/closure and contracts; reconcile exact inventory; define 24 IDs/targets; model anchors/error/follow-up; rubric/evidence/validation plan; only three specification and three roadmap files, one feature commit. No curricular publication or new CI claim.
- 12B T07–T09 separate approval: author canonical bank/schema and projections; reconcile only technical-questions status and affected pin/test expectations; verify exact content, source links, historical blobs and semantics.
- 12C T10–T12 separate approval: extend reusable validation with discriminating positive/negative controls for ID/order/count, missing/extra/duplicate fields, wrong locale, reference/status, rubric bounds/veto, wrong evidence credit, projection drift, unsafe paths and no automatic grading/execution; candidate Draft PR and real three-runner CI. Reuse historical 206 methods per runner, 618 total, 63 steps, 18 M09 slots, 48 calls, 18 guards, six shell/six hash records, 800 PS contrasts, 38 Desktop, four processes/eight expressions; do not imply new results before logs.
- 12D T13–T14 separate approval: read actual gates/Codex exact HEAD and independent semantic final audit AC01–22; authorized corrections only; avoid redundant reexecution.
- 12E T15 separate approval: protected guarded squash and real push/main validation AC23/24; official closure 13/19 only after evidence. No release, integration, administration or Sprint 13 implementation.

## Acceptance criteria

- [ ] AC-12.01 · Prior closure and exact signed protected baseline
- [ ] AC-12.02 · Trilingual specification, scope and approved 24-ID inventory
- [ ] AC-12.03 · Exactly 24 distinct open questions, 8/8/8
- [ ] AC-12.04 · One existing entry and three reserved localized pages; nine level sections
- [ ] AC-12.05 · Only authorized status transition; 85/3, 255 files, schema 0.2.0
- [ ] AC-12.06 · 252 prior curriculum blobs and all 48 assessment records unchanged
- [ ] AC-12.07 · Stable IDs/order and independent difficulty/seniority
- [ ] AC-12.08 · Published sources, exact locale links, prerequisites and no cycles
- [ ] AC-12.09 · Strict independent interview schema/catalog, identity pins and no prior schema drift
- [ ] AC-12.10 · Real semantic parity of stems, answers, errors, rubric and follow-ups
- [ ] AC-12.11 · Exact deterministic pages, meaningful content and navigation
- [ ] AC-12.12 · Self-contained unambiguous prompts and independently correct model answers
- [ ] AC-12.13 · Plausible mistakes and one discriminating follow-up per record
- [ ] AC-12.14 · Human C/J/V/S anchors, scoring bounds and critical veto; no automatic grading
- [ ] AC-12.15 · Junior foundation reasoning and safe choices
- [ ] AC-12.16 · Mid-level diagnosis and practical decisions
- [ ] AC-12.17 · Senior trade-off, evidence and boundary reasoning
- [ ] AC-12.18 · 24 documentary/manual records, explicit hypothetical traces, zero new native slots or credit
- [ ] AC-12.19 · Historical native/documentary classification and limitations retained
- [ ] AC-12.20 · Safety, privacy, local-only and no execution of learner answers
- [ ] AC-12.21 · Historical gates and focused negative regressions; exact actual three-runner logs
- [ ] AC-12.22 · Exact-HEAD Codex, threads and separate independent final audit
- [ ] AC-12.23 · Authorized guarded squash with signed main/identical tree/single parent/deletion/protection
- [ ] AC-12.24 · Actual push/main gates and official closure 24/24

## 12B · Implementation candidate

12B materializes 24 open technical interview records, 8/8/8, with complete localized stems, model answers, common errors, follow-ups and four item-specific human anchors C/J/V/S. Three exact reserved pages, nine level sections and 72 localized occurrences; 52 distinct published source IDs (canonical English concepts inspected, all 156 locale paths verified). 24 documentary/manual, zero new native slots/credit. Rubric 0/1/2 each, 0–8, 7–8 satisfactory/5–6 revise/0–4 insufficient and critical veto. Independent catalog/schema 1.0.0; projection renderer is read-only and reuses existing trusted path/strict JSON helpers. Manifest changes exactly one status; 85/3, 255 files, 72 materialized assessments. Existing 252 curriculum blobs and old assessment catalog/schema/projections unchanged. Prior validator changes only manifest pin and publication count 84→85; curriculum tests update expected entry/count and select remaining planned mock for collision test; method names preserved. Structural/schema-subset and localized code-span checks performed in memory, no full Python/CI execution or independent final semantic audit claimed; 12C–12E pending. No PR, merge, release or Sprint 13.

Catalog `d1d5b1cf76328591801b3fe105acdc059729c21a` · Schema `dfbd93140eb8ec5905a2fe0ad3e252bd2e833d8a` · Renderer `ca7c372c58ef2b67e7f54c0aa268bd36376fecd9` · Manifest `e51a3c2ae548bd2e3ddbfe71d490dc73fa92b3d1`.
