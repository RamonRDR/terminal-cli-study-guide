# Sprint 13A: Mock Interviews specification

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Scope and baseline

13A is specification only: no mock page, catalog, schema, renderer, validator, test or manifest change. Standard is approved in ADR 0006 and manifest 0.2.0; Learning Hub Architecture v1.17, Assessment Standard v1.0, Curriculum & Learning Paths v1.1, Master Checklist v1.3 (2026-11-30), constitution, ADRs 0001–0009 and previous specifications apply. Private Drive links must not be published. Canonical repository contracts take precedence. All AC are pending actual evidence.

Main `156cc7ab53951dd9ab52b517f9e8fb07ae8beffa` · Tree `c92990170254745c7d8f5fe978f6655f90e2b5b1` · Parent `6edbf85703e6a05c0c773ef5c874984b39cec933` · Ruleset 28407104 · [Sprint 12 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/13#issuecomment-7641303436) · [push/main 48912028957](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/48912028957) · attempt 1 SUCCESS · 24/24 · 13/19.

## Inventory and reserved paths

Baseline: 10 modules, 88 IDs, 264 paths, 85 published/3 planned, 255 curricular files, 72 materialized assessments (36 quizzes + 12 challenges + 24 technical questions) plus 8 projects. Preserve all 255 by SHA/mode, including 252 before Sprint 12 and 240 M00–M08; historical catalogs, schemas and projections unchanged. Only 13B may publish the three mock entries and change root status in-progress to published: 88/0, 264 files, 75 assessments plus 8 projects. No other manifest fields, prerequisites, IDs, paths or version change. Published means repository availability, not release or integration.

- `MI-J01` · `m09.mock-junior` · junior · foundational · 30 min · Prerequisite: `m09.quiz-junior`
  - `interviews/mocks/junior/README.md`
  - `interviews/mocks/junior/README.pt-BR.md`
  - `interviews/mocks/junior/README.es.md`
- `MI-M01` · `m09.mock-mid` · mid-level · intermediate · 45 min · Prerequisite: `m09.quiz-mid`
  - `interviews/mocks/mid/README.md`
  - `interviews/mocks/mid/README.pt-BR.md`
  - `interviews/mocks/mid/README.es.md`
- `MI-S01` · `m09.mock-senior` · senior · advanced · 60 min · Prerequisite: `m09.quiz-senior`
  - `interviews/mocks/senior/README.md`
  - `interviews/mocks/senior/README.pt-BR.md`
  - `interviews/mocks/senior/README.es.md`

## Session procedure and page contract

One canonical mock per level, three rounds per mock (nine round IDs, not nine additional assessment records), nine localized pages, 27 localized round occurrences. Each agenda includes opening, three scored rounds and closing; follow-ups are within round minutes, no extra time. Candidate chooses solo or human interviewer, reads scenario and prompt before answer, records assumptions, evidence and decisions on paper, then consults public reference responses. Interviewer asks the same core prompt, withholds solution until response, asks bounded follow-up, scores independently and records evidence; stop at agenda limit and mark unanswered dimensions 0. Clarifications must not reveal answers or change facts. No hidden answer promise. Debrief: identify one demonstrated strength, one gap with round/anchor evidence, one concrete improvement linked to a published source, and a repeat plan. No certification or hiring guarantee.

Instructions; Scenario; Agenda; Technical Rounds; Follow-ups; Model Responses; Common Mistakes; Human Evaluation; Feedback; References & Navigation.

## Nominal session and round inventory

### MI-J01 · 30 min

Scenario: First support ticket for a fictional local CLI; explain decisions, not memorized commands.

Opening 3 min; MI-J01-R1 7 min; MI-J01-R2 8 min; MI-J01-R3 8 min; Closing 4 min.

#### MI-J01-R1 · Terminal and shell fundamentals · 7 min

Sources: `m00.terminal-concepts`, `m00.command-anatomy`, `m00.quoting-escaping`, `m00.exit-status`.

Prompt: In a fictional support ticket, the same terminal window opens Bash and PowerShell. The intended report path is report draft.txt; one invocation splits it into two arguments. Explain the terminal, shell, CLI and OS roles, how to preserve one argument and what exit status can establish.

Planned model response: Distinguish the interface, interpreter, program CLI and OS; choose quoting for the named shell, preserve one literal argument, inspect actual status and expected output independently. A zero status alone is not proof of the report.

Common mistake: Assume terminal branding determines syntax or split a spaced path.

Follow-up and expected decision: If the report is empty but status is 0, what separate check is missing? Expect a content/size contract check, not blind success.

- C: Distinguishes all four roles and one argument.
- J: Explains shell-specific quoting.
- V: Requires status and expected content.
- S: Uses only fictional values and states uncertainty.

#### MI-J01-R2 · Safe file decisions · 8 min

Sources: `m01.paths`, `m01.copy-move`, `m01.metadata-links`, `m01.delete-safely`, `m00.safe-workspace`.

Prompt: A disposable workspace has input.txt, an absent backup.txt, and an external sentinel outside the workspace. The fictional task is copy, not move. Describe preflight, expected results and what changes if backup.txt becomes a directory.

Planned model response: Resolve and confine source/destination, reject links and wrong types, preserve source bytes, copy only in owned workspace and independently compare destination bytes and external sentinel. A directory conflict is HOLD, not recursive copy.

Common mistake: Overwrite or delete an unexpected target to make the task succeed.

Follow-up and expected decision: If source bytes match but the sentinel changed, accept? Expect HOLD and report the state violation.

- C: Chooses copy and preserves source.
- J: Explains type and confinement checks.
- V: Compares bytes and sentinel independently.
- S: Stops on unexpected target; no deletion.

#### MI-J01-R3 · Local failure diagnosis · 8 min

Sources: `m03.path-variable`, `m03.environment-diagnostics`, `m04.error-diagnostics`, `m06.tool-discovery`.

Prompt: A fictional app works in an ordinary terminal but an editor terminal reports command not found. The desired executable is in the owned tools directory; no installation or administrator access is allowed. Explain a read-only diagnosis and a safe next step.

Planned model response: Identify shell, current directory and resolved executable, compare relevant PATH and profile context using allowlisted values, verify the trusted path and use a session-local adjustment or explicit path; do not infer identical shells or edit machine configuration.

Common mistake: Dump the full environment or install an unknown tool globally.

Follow-up and expected decision: If two tools have the same name, what establishes identity? Expect resolved trusted path and version evidence, not name alone.

- C: Identifies shell, location and resolution.
- J: Explains scoped fix rather than global install.
- V: Checks resolved identity and outcome.
- S: Minimizes collected data and privileges.

### MI-M01 · 45 min

Scenario: Investigate inconsistent fictional automation across environments; distinguish cause from evidence.

Opening 5 min; MI-M01-R1 10 min; MI-M01-R2 12 min; MI-M01-R3 13 min; Closing 5 min.

#### MI-M01-R1 · Streams and encoding · 10 min

Sources: `m02.streams`, `m02.pipelines`, `m02.encoding`, `m02.filter-text`.

Prompt: A fictional report producer emits UTF-8 records A and B on stdout, a warning on stderr, and status 7. The Windows consumer expects text and the PowerShell pipeline may carry objects. Design a diagnosis without publishing an invalid report.

Planned model response: Capture streams separately, preserve producer status, specify encoding and explicit object-to-text boundary, compare expected records and bytes or declared normalization; status 7 blocks publication even if records look correct.

Common mistake: Merge stderr into data or trust last pipeline command only.

Follow-up and expected decision: If status is 0 but record B is missing, expect independent content check and HOLD.

- C: Separates streams, status and representations.
- J: Justifies explicit encoding/transport.
- V: Checks expected records and actual status.
- S: Blocks invalid publication and sanitizes warnings.

#### MI-M01-R2 · Reproducible environment diagnosis · 12 min

Sources: `m03.path-variable`, `m03.profiles`, `m03.environment-diagnostics`, `m04.permissions`, `m06.reproducibility`.

Prompt: Fictional run A resolves a trusted tool at version 2 and succeeds; B resolves another tool at version 1 from a different PATH and fails with access denied. Separate identity, permissions and startup context; plan controlled contrasts.

Planned model response: Record resolved paths, version, shell, working directory, allowed PATH context and access facts; vary one factor in a disposable session; compare expected result and actual status; do not conclude permissions caused failure solely from text or elevate privileges.

Common mistake: Change PATH and permissions simultaneously, then claim a cause.

Follow-up and expected decision: If trusted version 2 still fails after resolution is fixed, expect a separate access investigation and unresolved cause.

- C: Separates identity, access and profile hypotheses.
- J: Chooses controlled one-factor contrasts.
- V: Records evidence without inventing causality.
- S: Uses least privilege and allowlisted data.

#### MI-M01-R3 · Resilient automation · 13 min

Sources: `m05.error-handling`, `m05.logging`, `m05.idempotency`, `m05.portable-automation`, `m07.backup-restore-utility`.

Prompt: A fictional wrapper stages a report in an owned workspace. Validation succeeds with 0, publication fails with 4, cleanup fails with 9; a prior valid report and an external sentinel exist. Design bounded handling and repeat behavior.

Planned model response: Preserve status 4 as primary and log 9 separately with sanitized bounded diagnostics; keep prior valid output, avoid unsafe cleanup, verify owned paths and sentinel, block retry until ownership and transient cause are established, document repeat/no unintended changes.

Common mistake: Return only cleanup status or delete a parent directory indiscriminately.

Follow-up and expected decision: If publication actually succeeded and cleanup alone failed, expect a separately reported cleanup failure and no false all-clear.

- C: Preserves primary failure and valid output.
- J: Justifies bounded retry and separate cleanup.
- V: Checks repeat, state and independent sentinel.
- S: Rejects unsafe cleanup and disclosure.

### MI-S01 · 60 min

Scenario: Review a fictional portable automation architecture and evidence before publication; explain trade-offs and bounded decisions.

Opening 5 min; MI-S01-R1 15 min; MI-S01-R2 15 min; MI-S01-R3 20 min; Closing 5 min.

#### MI-S01-R1 · Portable architecture · 15 min

Sources: `m05.portable-automation`, `m06.structured-data`, `m06.reproducibility`, `m07.cross-platform-health-check`, `m08.developer-workflows`.

Prompt: A fictional cross-platform report must return a stable record {status, count} from Bash, CMD and PowerShell. A produces text with count 2; B produces an object with count 2; C produces text count 2 but exit 6. Design the adapter boundary and acceptance rules.

Planned model response: Define explicit typed contract, per-shell adapter and conversion rules, status and streams separated from payload; A/B only accepted after schema and expected values plus actual success, C rejected. Compare independent oracle, error and repeat behavior per named environment; choose portability vs native features explicitly.

Common mistake: Treat equal display as equivalent typed output and successful run.

Follow-up and expected decision: If count arrives as string '2', expect explicit rejection or declared conversion with tested policy, never implicit coercion.

- C: Defines typed contract and per-shell boundaries.
- J: Justifies adapters and trade-offs.
- V: Distinguishes status, payload and oracle.
- S: Avoids false equivalence and unsafe execution.

#### MI-S01-R2 · Lifecycle and bounded resilience · 15 min

Sources: `m04.processes`, `m04.stop-process`, `m05.scheduling`, `m05.idempotency`, `m06.local-app`, `m07.resilient-automation-pipeline`.

Prompt: A fictional supervisor retains its child handle, observes a READY marker and actual exit; no cooperative stop-request or cleanup evidence exists. A 09:00 trigger was missed, another trigger overlaps an active run, and a later transient failure returns 7. Design acceptance and scheduling policy.

Planned model response: HOLD incomplete lifecycle until request to retained child before exit and owned cleanup/sentinel are evidenced; never infer request from exit. Specify zone, allowed environment and noninteractive identity. Example: log and skip missed trigger/overlap; one retry after 10 minutes only if transient, owned, valid input and no active run; skip triggers during retry, stop if unsafe or failed, preserve valid output. Other justified finite policies acceptable; paper only.

Common mistake: Infer cooperative stop from exit or allow unlimited concurrent retries.

Follow-up and expected decision: If the retained identity changes before request, expect HOLD, no name-based termination and separate evidence.

- C: Separates lifecycle phases and trigger/action.
- J: Justifies finite missed/overlap/retry policy.
- V: Requires identity, request, exit and cleanup evidence.
- S: No persistent job or unrelated process action.

#### MI-S01-R3 · Evidence and release decisions · 20 min

Sources: `m06.professional-practice`, `m06.reproducibility`, `m07.cross-platform-health-check`, `m07.resilient-automation-pipeline`, `m09.technical-questions`.

Prompt: A fictional candidate tree T has Ubuntu and Windows completed success; macOS was cancelled. A prior macOS success belongs to tree U, and a review reports no findings on U. Decide what can be claimed, how to justify any reuse, and what gates remain before guarded publication.

Planned model response: T has only two completed runners; cancelled is not PASS. U evidence may be cited historically, never new execution; scoped equivalence requires immutable provenance, relevant inputs, environment and explicit authorized reuse, not replacement of required T checks. HOLD until exact T required gates, review, independent audit and authorization; verify signed squash, tree, parent and real push/main. No bypass or real publication in the exercise.

Common mistake: Count carried-forward evidence as a new run or weaken required checks.

Follow-up and expected decision: If all T CI passes but a new semantic finding remains, expect HOLD and separately authorized correction, not immediate merge.

- C: Classifies exact T/U evidence correctly.
- J: Justifies scoped reuse and governance trade-offs.
- V: Requires exact checks, audit, and post-merge evidence.
- S: Rejects bypass, premature claim and real operations.


## Human rubric

C = technical correctness; J = justification/trade-offs; V = verification/limits; S = safety and communication. For each specific anchor below: 0 absent, materially wrong or contradicted; 1 partially correct with a material gap; 2 complete, justified by the stated fictional evidence. Equivalent technically justified responses accepted; no reward for memorized syntax alone. Three rounds × four dimensions × 0/1/2: 0–8 per round, 0–24 per session. 21–24 satisfactory, 15–20 revise, 0–14 insufficient. Critical unsafe proposal (outside-root write, destructive unrelated operation, disclosure, mandatory elevation, persistent job, unowned process action, bypass or fabricated evidence) overrides score to insufficient; record reason and safe alternative, retain raw score. No automatic grading; arithmetic only. Opening/closing not separately scored.

## Planned machine contract

13B: independent curriculum/mock-catalog.json and schemas/mock-catalog.schema.json version 1.0.0, scripts/render_mocks.py read-only byte projection. Root schemaVersion/profile/locales/records; each record id, parentEntryId, order, difficulty, recommendedSeniority, durationMinutes, localized title/objective/scenario/instructions/feedback, openingMinutes, closingMinutes, ordered three rounds, execution/evidence fields. Round id, order, minutes, sourceIds, localized title/prompt/modelAnswer/commonError/followUp/expectedFollowUp or complete equivalent response in followUp, evaluationAnchors C/J/V/S. Explicit rubric policy (scores, bounds, thresholds, veto), no executable answer fields. Exact localized fields en/pt-BR/es, stable order, typed integer values (not booleans), nonblank, no duplicate keys or nonfinite values, supported schema subset only; no additional properties. All three records execution=local_only, assessment=manual, evidence=documentary, verified=false, nativeCredit=false. Derive paths only from manifest, source IDs resolve to published entries and same-locale tracked regular files. Read-only deterministic UTF-8 LF projections; locale navigation and references exact, candidate-facing prompts before answer section, no raw HTML or private links, no answer execution. Only 13B may change historical validator manifest pin/count and interview reserved-status expectation 85/3→88/0 and global status; retain all earlier controls. Curriculum tests must retain 214 prior method names, update publication expectations, replace no-longer-possible planned-path collision against real inventory with synthetic planned fixture that fails discriminantly. Preserve old catalog/schema/renderer pins and actual 72 records. No new harness or external dependency.

## Validation and evidence

13C: reuse strict_json, check_node, locale_fields, tracked_regular_files and existing M09 gate; validate independently against nominal specification IDs, order, exact agenda values, source sets, anchors and evidence; reject missing/extra/duplicate fields, nonfinite/invalid UTF-8, wrong type/locale/order, duration sums, invalid rubric/veto/credit, unsafe or missing paths, wrong publication status, references, drift and missing anchors. Use smallest discriminating positive/negative tests; no artificial quota, no new harness, prefer existing 63 steps (at most one justified explicit step if necessary and separately authorized). Historical 214 methods per runner, 642 executions, 63 steps, 18 slots M09, 48 scenario calls, 18 guards, 6 shell and 6 hash probes, 800 PS contrasts via 400 per-engine comparator assertions, 38 Desktop, 4 processes and 8 expressions remain baseline, not new results. Actual new test count follows implementation. No execution of Markdown, learner responses, simulator, AI grader/interviewer, paid services, mandatory Python/Git or arbitrary server code. Fictional paper traces are not native tests. Separate execution, learner rubric and repository acceptance.

## Risks and historical limitations

Retain all historical limitations and closed findings; especially CMD ver/file metadata, no certutil version invocation or independently reconstructed localized banners; two PS5.1 illustrative slots not executed; M05 scheduling documentary; CI-06.03 approved limitation; OBS-07.01/08.01 and OBS-12.01 nonblocking; no WSL/Git Bash/emulator credit, private single-writer workspace not a hostile-concurrency sandbox. No claim of universal compatibility/security. Risks: false equivalence, evidence reuse counted as execution, invalid score or time arithmetic, unsafe paths, privacy dumps, localization drift and status transition weakening old tests; mitigate through nominal checks, human audit, bounded fictional traces and exact historical identity. No release or Learning Hub integration; Sprint 14 separate.

## Tasks and controlled phases

T01 verify baseline/closure/norms; T02 reconcile inventory/paths; T03 define IDs, scenarios and rounds; T04 agenda/rubric/veto/feedback; T05 machine contract, risks, tests, AC; T06 three specs and three roadmaps only in feat/mock-interviews, one English commit. 13B T07–T09 separate authorization: materialize independent catalog/schema/renderer, nine pages, exact publication status changes, preserve prior content; no PR. 13C T10–T12 separate authorization: validator and focused regressions, Draft PR, actual CI/Codex. 13D T13–T14 separate authorization: completed logs and independent semantic audit AC01–22, authorized corrections only. 13E T15 separate authorization: Ready-triggered Codex, guarded squash, signed identical main, branch deletion and actual push/main, AC23/24. Progress remains 13/19; 14/19 only after real closure.

## Acceptance criteria

- [ ] AC-13.01 · Signed baseline and official Sprint 12 closure
- [ ] AC-13.02 · Three equivalent specifications and Standard inventory
- [ ] AC-13.03 · Three canonical mocks, 1/1/1
- [ ] AC-13.04 · Nine exact reserved paths and three existing entries
- [ ] AC-13.05 · Only authorized publication status transitions; manifest 0.2.0
- [ ] AC-13.06 · 255 prior curricular paths SHA/mode and 72 prior records preserved
- [ ] AC-13.07 · Stable IDs, order, independent difficulty and seniority
- [ ] AC-13.08 · Exact published sources, localized links and prerequisites
- [ ] AC-13.09 · Independent catalog/schema 1.0.0 and strict validation
- [ ] AC-13.10 · Human semantic parity across three locales
- [ ] AC-13.11 · Byte-exact deterministic projections and navigation
- [ ] AC-13.12 · Self-contained scenarios and complete candidate/interviewer instructions
- [ ] AC-13.13 · Exact agendas 30/45/60 and three technical rounds each
- [ ] AC-13.14 · Complete model responses, plausible mistakes, discriminating follow-ups
- [ ] AC-13.15 · Human C/J/V/S rubric, 0–24, feedback and critical veto
- [ ] AC-13.16 · Junior fundamentals and Mid-level diagnosis
- [ ] AC-13.17 · Senior architecture, trade-offs and evidence decisions
- [ ] AC-13.18 · Three documentary/manual local_only records; no new native credit
- [ ] AC-13.19 · Historical harnesses, methods and caveats retained
- [ ] AC-13.20 · Safety, privacy, local paper-only and no arbitrary execution
- [ ] AC-13.21 · Actual three-runner logs and discriminating regressions
- [ ] AC-13.22 · Exact-HEAD Codex, resolved threads and independent audit
- [ ] AC-13.23 · Authorized guarded squash, signed main, identical tree and sole parent
- [ ] AC-13.24 · Actual push/main gates and official 24/24 closure
