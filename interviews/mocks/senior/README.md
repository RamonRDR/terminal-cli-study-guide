# Senior mock interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Instructions

Objective: Demonstrate architecture and trade-off reasoning in a 60-minute mock

Prerequisites: [Senior quizzes](../../../quizzes/senior/README.md)

Choose solo or a human interviewer. Work on paper with fictional data; do not run answers, contact networks, install tools, elevate privileges or create persistent jobs. Read scenario and prompts before public answers. Record assumptions, decisions and expected evidence. Interviewer: ask the same core prompt and bounded follow-up within round time, clarify without revealing answers or changing facts, score independently and record evidence. Stop at the agenda limit; unanswered dimensions receive 0. Solo learners self-assess after responding. No hidden answer promise or AI interviewer.

Documentary/manual; local_only; zero native credit. All traces are fictional, not native executions. Historical evidence applies only within its documented scope.

## Scenario

Review a fictional portable automation architecture and evidence before publication; explain trade-offs and bounded decisions.

Recommended seniority: Senior · Difficulty: Advanced.

## Agenda

- Opening · 5 min
- MI-S01-R1 · 15 min
- MI-S01-R2 · 15 min
- MI-S01-R3 · 20 min
- Closing · 5 min

60 min

## Technical Rounds

### MI-S01-R1 · Portable architecture

A fictional cross-platform report must return a stable record {status, count} from Bash, CMD and PowerShell. A produces text with count 2; B produces an object with count 2; C produces text count 2 but exit 6. Design the adapter boundary and acceptance rules.

### MI-S01-R2 · Lifecycle and bounded resilience

A fictional supervisor retains its child handle, observes a READY marker and actual exit; no cooperative stop-request or cleanup evidence exists. A 09:00 trigger was missed, another trigger overlaps an active run, and a later transient failure returns 7. Design acceptance and scheduling policy.

### MI-S01-R3 · Evidence and release decisions

A fictional candidate tree T has Ubuntu and Windows completed success; macOS was cancelled. A prior macOS success belongs to tree U, and a review reports no findings on U. Decide what can be claimed, how to justify any reuse, and what gates remain before guarded publication.

## Follow-ups

**MI-S01-R1** If count arrives as string '2', how should the typed contract handle it?

**MI-S01-R2** If the retained identity changes before request, what decision and evidence are required?

**MI-S01-R3** If all T CI passes but a new semantic finding remains, what decision is required?

## Model Responses

**MI-S01-R1** Define explicit typed contract, per-shell adapter and conversion rules, status and streams separated from payload; A/B only accepted after schema and expected values plus actual success, C rejected. Compare independent oracle, error and repeat behavior per named environment; choose portability vs native features explicitly. For example, require status as an enumerated string and count as a nonnegative integer; separately require actual exit 0 and expected count 2 for acceptance. C fails the exit condition. Choose a shared logical contract with thin native adapters rather than a universal script: preserve PowerShell object semantics until serialization and avoid pretending Bash and CMD have the same object pipeline, at the cost of maintaining and testing an adapter per environment. Illustrative payload has exactly status (case-sensitive enum ready or error) and count (nonnegative integer, not boolean or string); process exit and diagnostics are separate. For native text, declare UTF-8 and fixed grammar such as status=ready;count=2 with final newline; parse strictly and explicitly convert the validated decimal field. For PowerShell objects, extract exactly the two named typed properties and validate before serializing to the same canonical representation. Reject duplicate, missing or extra fields, malformed bytes or numbers and implicit coercion. Independent oracle from the fictional expected result requires status ready and count 2 plus actual process exit 0; matching display or payload status does not prove process success. A and B provide count 2 only: accept conditionally if remaining payload, transport and exit evidence match, never invent missing statuses. C is HOLD because exit 6 fails independently. Negative paper contrasts: string count '2' in typed object is rejected unless an explicit tested conversion policy is chosen; error with exit 0 and count 2 is also HOLD. Repeat with same fixed input must produce the same canonical payload and verified exit without unintended state changes; compare independent expected values rather than merely comparing adapters. Equivalent justified contracts accepted; no execution.

**Expected follow-up response:** Explicit rejection or declared conversion with tested policy, never implicit coercion.

**MI-S01-R2** HOLD incomplete lifecycle until request to retained child before exit and owned cleanup/sentinel are evidenced; never infer request from exit. Specify zone, allowed environment and noninteractive identity. Example: log and skip missed trigger/overlap; one retry after 10 minutes only if transient, owned, valid input and no active run; skip triggers during retry, stop if unsafe or failed, preserve valid output. Other justified finite policies acceptable; paper only. Bind READY to the retained child and declared marker within the bound; missing request and cleanup remain separate unresolved phases. This policy is paper-only, never a scheduler installation. Concrete paper policy: interpret 09:00 in UTC to avoid daylight-saving ambiguity. Use fictional permitted noninteractive report-worker account without elevation, working directory equal to the verified owned disposable root, and verified absolute path of the trusted interpreter selected for the named environment. Allow only declared locale/encoding and minimal trusted PATH; do not inherit personal profiles, secrets or full interactive environment. Require readiness within 10 seconds of start with marker plus retained child identity, cooperative request before exit to the same live child, exit confirmation within 5 seconds of request, and total 60-second run deadline including those phases. Reserve the last 5 seconds for stop confirmation if still active. On timeout or identity change mark HOLD, stop accepting output and new triggers, request cooperative stop only while the same owned child is verified live and within bound; if exit cannot be confirmed, report unresolved lifecycle, do not terminate by name, touch unrelated processes or clean possibly active files. Verify owned cleanup and external sentinel independently only after confirmed exit and identity/state checks. An observed exit cannot recreate a past stop request: require contemporaneous evidence or keep that run incomplete. A separately identified fictional attempt may demonstrate missing phases but cannot repair old evidence. Skip missed triggers to avoid unbounded catch-up, skip overlaps to prevent concurrent writes, permit one retry after 10 minutes for stated transient failure 7 only if ownership, valid input, prior output/sentinel integrity and safe cleanup are confirmed and no run is active. Skip triggers during retry; on failure or uncertainty HOLD and stop. Use bounded sanitized event records of trigger, phase, identity evidence and actual outcome, not private paths or raw environment. Other justified finite policies accepted; documentary decision table only, not scheduler or process action.

**Expected follow-up response:** HOLD, no name-based termination and separate evidence.

**MI-S01-R3** T has only two completed runners; cancelled is not PASS. U evidence may be cited historically, never new execution; scoped equivalence requires immutable provenance, relevant inputs, environment and explicit authorized reuse, not replacement of required T checks. HOLD until exact T required gates, review, independent audit and authorization; verify signed squash, tree, parent and real push/main. No bypass or real publication in the exercise. Report T as partial with two successes and one cancellation; U remains historical and cannot replace a required T check.

**Expected follow-up response:** HOLD and separately authorized correction, not immediate merge.

## Common Mistakes

- MI-S01-R1: Treat equal display as equivalent typed output and successful run.
- MI-S01-R2: Infer cooperative stop from exit or allow unlimited concurrent retries.
- MI-S01-R3: Count carried-forward evidence as a new run or weaken required checks.

## Human Evaluation

C = technical correctness; J = justification/trade-offs; V = verification/limits; S = safety and communication. For each specific anchor below: 0 absent, materially wrong or contradicted; 1 partially correct with a material gap; 2 complete, justified by the stated fictional evidence. Equivalent technically justified responses accepted; no reward for memorized syntax alone. Three rounds × four dimensions × 0/1/2: 0–8 per round, 0–24 per session. 21–24 satisfactory, 15–20 revise, 0–14 insufficient. Critical unsafe proposal (outside-root write, destructive unrelated operation, disclosure, mandatory elevation, persistent job, unowned process action, bypass or fabricated evidence) overrides score to insufficient; record reason and safe alternative, retain raw score. No automatic grading; arithmetic only. Opening/closing not separately scored.

**MI-S01-R1**

- C: Defines typed contract and per-shell boundaries.
- J: Justifies adapters and trade-offs.
- V: Distinguishes status, payload and oracle.
- S: Avoids false equivalence and unsafe execution.

**MI-S01-R2**

- C: Separates lifecycle phases and trigger/action.
- J: Justifies finite missed/overlap/retry policy.
- V: Requires identity, request, exit and cleanup evidence.
- S: No persistent job or unrelated process action.

**MI-S01-R3**

- C: Classifies exact T/U evidence correctly.
- J: Justifies scoped reuse and governance trade-offs.
- V: Requires exact checks, audit, and post-merge evidence.
- S: Rejects bypass, premature claim and real operations.

## Feedback

Record one demonstrated strength and one gap with round/anchor evidence, one concrete improvement linked to a published curriculum source, and a repeat plan with a progress check. Record C/J/V/S scores, total, veto reason and safe alternative if applicable, and final human judgment. Accept justified technically equivalent approaches. No certification or hiring guarantee.

## References & Navigation

MI-S01-R1: [Portable automation](../../../modules/m05/portable-automation/README.md) · [Structured data at the CLI](../../../modules/m06/structured-data/README.md) · [Reproducible CLI workflows](../../../modules/m06/reproducibility/README.md) · [Cross-platform Health Check](../../../projects/cross-platform-health-check/README.md) · [Developer workflows](../../../command-reference/developer-workflows/README.md)

MI-S01-R2: [Process inspection](../../../modules/m04/processes/README.md) · [Stopping disposable processes](../../../modules/m04/stop-process/README.md) · [Scheduling concepts](../../../modules/m05/scheduling/README.md) · [Idempotency and dry runs](../../../modules/m05/idempotency/README.md) · [Local application lifecycle](../../../modules/m06/local-app/README.md) · [Resilient Automation Pipeline](../../../projects/resilient-automation-pipeline/README.md)

MI-S01-R3: [Professional CLI practices](../../../modules/m06/professional-practice/README.md) · [Reproducible CLI workflows](../../../modules/m06/reproducibility/README.md) · [Cross-platform Health Check](../../../projects/cross-platform-health-check/README.md) · [Resilient Automation Pipeline](../../../projects/resilient-automation-pipeline/README.md) · [Technical questions](../../questions/README.md)

[Guide](../../../README.md) · [Previous: Mid-level mock interview](../mid/README.md)
