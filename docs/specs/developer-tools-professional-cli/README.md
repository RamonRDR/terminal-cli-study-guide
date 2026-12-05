# Sprint 08 · Developer Tools & Professional CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Scope

Sprint 07 CLOSED on 2026-12-04, 24/24 accepted. Signed main, single parent, PR #8 squash, feature deleted, protected main, Ruleset 28407104 unchanged. Post-merge attempt 1: 51/51 steps, 444/444 unit executions (148 per runner, 426 historical + 18 M05), 30/30 native M05, 68 invocations, six separate probes, S4 6/6. M00–M04 preserved; M04 106/106 required native of 108 planned, 52 full and two mixed groups; PS5.1 Jobs B and Stop Process B illustrative only, not executed/no credit, PS7 equivalents verified. Zero required failures/HOLD. CR-06.01 closed; CI-06.01–02 PASS; CI-06.03 approved coverage limitation, not repaired defect/proven cause; M04-01–02 PASS, M04-03 conditional PASS. 27 historical findings (FMA-01–15, CR-01–06, CI-04.01–04, CI-05.01–02) remain closed, not newly forensically audited. OBS-07.01 accepted nonblocking editorial observation; future lesson edits separately authorized. Scheduling documentary only; CMD private single writer, no hostile-concurrency atomicity, atime/runtime cache excluded, bounded direct child not a hostile-code sandbox.

`327f6ba7a9ae8b54229b04e3e4d5a57a297d11f8` · tree `cba79f7e26b10dc805bc722e756146d748be76ef` · parent `4d9e2ac0f17dea9a7a4807cc4996743758c02833` · manifest `e038e2b2e00335686acd2850bf98eae6d30ac73d`.

[RC07-07](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7418108931) · [RC07-03](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7416346426) · [RC07-06](https://github.com/RamonRDR/terminal-cli-study-guide/pull/8#issuecomment-7417146748) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47373901650).

08A approved documentation-only scope: M06 intermediate / Mid-level, prerequisite M05. Nine existing canonical IDs, 27 future localized files, 270 ordered sections. Preserve 147 prior lesson blobs, 49 published / 39 planned, 88 IDs, 264 paths, Standard, contract 0.2.0. Targets after 08B only: 58 published / 30 planned, 174 lesson files. S1–S4: 24 mandatory planned slots (Ubuntu 4, macOS 8, Windows 12), not executed. S3 harness-supervised lifecycle with native shell verification; S4 native text transport, PowerShell structured handling and independent Python stdlib oracle. Optional tools documentary/manual; Python/Git optional for learners; no new installs. Preserve 148 historical unit methods per runner and prior gates. 08B–08E pending separate approvals.

## Canonical lessons

| ID | Title | Objective | Prerequisite | Focus | Coverage |
|---|---|---|---|---|---|
| `m06.tool-discovery` | Developer tool discovery | Identify installed tool versions and invocation requirements | `m05.portable-automation` | Trusted resolution, PATH, aliases, versions and absence | S1 |
| `m06.workspace-layout` | Workspace organization | Organize a reproducible local project workspace | `m06.tool-discovery` | Private workspace, relative paths and fictional fixtures | S2 |
| `m06.editor-terminal` | Editor-integrated terminal | Identify editor terminal profile and working directory | `m06.workspace-layout` | Editor profile, cwd and manual GUI inspection | S2 + DOC |
| `m06.git-cli-context` | Git CLI context | Recognize optional Git workflow commands and refer to the independent Git guide | `m06.editor-terminal` | Optional local Git status/diff and independent Git guide | DOC |
| `m06.runtime-cli` | Runtime CLI context | Identify runtime entry points and version-dependent invocation | `m06.git-cli-context` | Optional Python/Node.js entry points and arguments | S1 + DOC |
| `m06.local-app` | Local application lifecycle | Plan start, check and stop steps for a disposable local application | `m06.runtime-cli` | Prepare, start, readiness, cooperative stop, cleanup; Python-independent learner alternative | S3 + QA |
| `m06.structured-data` | Structured data at the CLI | Recognize JSON and CSV handling differences between shells | `m06.local-app` | JSON/CSV, quoted delimiters, encoding, text versus objects | S4 |
| `m06.reproducibility` | Reproducible CLI workflows | Record inputs, versions, outputs and repeatable steps | `m06.structured-data` | Record sanitized inputs, versions, outputs/status and repeat | S4 |
| `m06.professional-practice` | Professional CLI practices | Review a local workflow for safety, clarity and verification | `m06.reproducibility` | Review safety, least privilege, clarity and verification | S1–S4 + DOC |

Ten ordered nonempty sections: Objective, Prerequisites, Concepts, Examples, Expected results, Common errors, Safety, Guided activity, Summary, Navigation. Exact locale objectives, titles, prerequisites, standalone locale/navigation rows, no placeholders or links to absent lessons.

## Tools and boundaries

One available shell for learner practice. Python stdlib required only for maintainer QA; Git already used by CI, optional for learner and documentary in M06. VS Code, Windows Terminal, Node.js, npm, jq optional manual/documentary; no added CI dependency. Git Bash/WSL and emulators unverified; Docker, deployment and paid infrastructure outside scope. Refer to independent Git Study Guide, no duplicated curriculum. Missing optional tool: read-only/manual alternative, no coverage credit.

## Representative coverage

- S1 · Tool discovery: resolve a fixed known tool in controlled PATH and compare against trusted executable identity; detect a fixed fictional absent name. Explicit status; never launch unknown tool. Version probes separate. Optional runtime examples not native certification.

- S2 · Workspace context: private known fixtures, name with spaces, cwd identity, relative read and missing file. Exact content/status, unchanged inventory; no GUI certification.

- S3 · Local application lifecycle: reuse suitable M04 Worker and laboratory. Harness starts owned direct child, confirms identity/readiness, cooperative stop, actual exit/status, timeout and cleanup. Native shell verifies fixed readiness/state and result, with contrasting not-ready or stopped state as appropriate. Distinguish harness from native observations; no six independent native service supervisors, HTTP server, listening port or persistent service.

- S4 · Structured and reproducible workflow: fictional fixed JSON/CSV with spaces and quoted delimiters. Bash/Zsh/CMD native text transport; PowerShell 5.1/7 native structured handling. Independent Python stdlib semantic oracle checks intended records, exact result/status, repeatability, unchanged input/inventory. Discriminating malformed/incorrect record control at appropriate parser/oracle layer. No claim of full parsing in Bash/CMD or identical rejection semantics.

| Environment | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Linux Bash | P | P | P | P |
| macOS Bash | P | P | P | P |
| macOS Zsh | P | P | P | P |
| Windows CMD | P | P | P | P |
| Windows PowerShell 5.1 | P | P | P | P |
| PowerShell 7 | P | P | P | P |

## Safety and risks

Reuse suitable shell_runtime, verified_executable, laboratory/Lab, environment, bounded, Worker and cases without changing historical harnesses. Fixed scripts/argv, trusted executables, private workspace, fictional inputs, bounded time/output, exact status and expected result; verify ownership, containment, identity and inventory, reject links/reparse points, unexpected targets and replacements. Cleanup fail closed. No arbitrary commands/eval, Markdown execution, external network, downloads/installs, elevation, policy changes, personal settings, real secrets, broad deletion or persistent jobs. Sanitized logs; bounded direct child not hostile-code sandbox. Missing required runtime, failed oracle or cleanup blocks gate, no silent skip/substitution. Risks: tool shadowing, collisions, orphan child, malformed data, false compatibility, disclosure, scope creep. Use existing controls and minimal discriminating negative tests; no artificial quota or new supervisor.

## Implementation plan and tasks

- 08A / T01–T03: verify baseline/governance; consolidate Sprint 07; record trilingual spec, plan, tasks and criteria. Nine approved docs only; no lessons, manifest, scripts, tests, workflow or PR.

- 08B / T04–T06: separately authorize nine EN lessons, equivalent PT-BR/ES, verify links, semantic parity, safety and template; after all 27 exist update exactly nine M06 statuses and necessary existing curriculum expectations; preserve 147 prior lesson blobs.

- 08C / T07–T09: separately authorize four scenarios, minimal synthetic regressions, locale group and one workflow step; scripts/m06_smoke.py, tests/test_m06_smoke.py, scripts/validate.py, .github/workflows/quality.yml as needed; draft PR. Preserve 148 historical methods/runner, all earlier gates. 54 CI steps projected, not evidence.

- 08D / T10–T12: actual logs of three runners, exact HEAD/tree, Codex, correct material findings only with authorization, independent Final Pre-Merge Audit AC-08.01–22. Stop speculative diagnostic loops; coverage exceptions require approval.

- 08E / T13–T14: separately authorize squash with expected HEAD, confirm automatic review if triggered; verify signed main, exact tree, single parent, branch deletion, ruleset, real post-merge CI; separately authorize trilingual closure 24/24.

## Acceptance criteria

- [ ] AC-08.01 · Sprint 07 closure consolidated with real evidence
- [ ] AC-08.02 · Exact baseline/governance preserved
- [ ] AC-08.03 · Approved trilingual spec, plan and tasks
- [ ] AC-08.04 · Nine M06 IDs preserved
- [ ] AC-08.05 · 27 localized files and 270 sections materialized
- [ ] AC-08.06 · 147 prior lesson blobs identical
- [ ] AC-08.07 · EN/PT-BR/ES structural and material semantic parity
- [ ] AC-08.08 · Canonical titles, objectives, order, prerequisites
- [ ] AC-08.09 · 264 reserved paths preserved
- [ ] AC-08.10 · Standard inventory unchanged
- [ ] AC-08.11 · Contract 0.2.0 unchanged
- [ ] AC-08.12 · 58 published / 30 planned only after materialization
- [ ] AC-08.13 · S1 tool discovery and absence handling
- [ ] AC-08.14 · S2 workspace, paths and context
- [ ] AC-08.15 · Editor and Git documentary, no unsupported certification
- [ ] AC-08.16 · Optional runtimes and invocation prerequisites clear
- [ ] AC-08.17 · S3 supervised lifecycle, native verification and actual exit
- [ ] AC-08.18 · S4 transport and interpretation per declared coverage
- [ ] AC-08.19 · S4 repeatability and expected state preservation
- [ ] AC-08.20 · Safety, limits, cleanup and discriminating negative regressions
- [ ] AC-08.21 · Real CI three runners, 24 required slots and historical gates
- [ ] AC-08.22 · Exact-HEAD Codex and independent final audit
- [ ] AC-08.23 · Explicitly authorized verified squash
- [ ] AC-08.24 · Actual post-merge validation and official closure

## Evidence and governance

All criteria pending their gates. P = required planned slot; DOC = documentary/manual; QA = harness evidence. Record actual OS/shell/version, fixed operation, status, oracle and cleanup; separate native observations, harness supervision, synthetic tests and documentary evidence; no locale multiplication or future PASS. Ruleset 28407104, strict checks, linear history, resolved threads, no bypass/direct main push, squash only, auto-merge off, feature auto-delete. Conventional Commits English. No release or next sprint without approval.

Standard inventory: quizzes 12/12/12, challenges 4/4/4, technical questions 8/8/8, projects 3/3/2, mocks 1/1/1 (30/45/60 min), 75 assessment records, 120 reference operations, 14 categories.

[Roadmap](../../roadmap.md) · [Constitution](../project-foundation/constitution.md) · [Contract](../project-foundation/contracts/README.md) · [M05](../shell-scripting-automation/README.md).

## Sprint 08B content candidate (supersedes the 08A pending content status)

08B materializes all nine M06 canonical lessons: 27 localized files, 270 ordered nonempty sections, 264 local link occurrences and three external references to the independent Git Study Guide, 75 fenced code/data occurrences (25 per locale, identical per lesson), 1698 lesson lines. The 147 previous lesson blobs are preserved; only nine M06 entry statuses transition to published after all files exist in the prepared tree. Candidate: 58 published / 30 planned, 174 lesson files, 88 IDs, 264 paths, Standard, schema 0.2.0. Three existing publication expectations in tests/test_curriculum.py adapted (published module set, 174 paths, planned collision moved to M07); all historical methods and negative controls retained. Static checks of prepared Git blobs: titles, objectives, ordered headings, nonempty prose, locale/prerequisite/navigation links, physical lines and fenced example parity; no missing local target. EN/PT-BR/ES instructional meanings reviewed during authoring. Examples and activities are manual/documentary, not executed native evidence. Git, Python and optional runtimes remain optional for learners; foreground lifecycle example independent of Python is not S3 harness execution. S3 and S4 evidence boundaries unchanged. No harness, workflow, prior lessons, README or QA script changes. 148 historical methods per runner retained in source; no new CI, local unit or native test execution claimed. 24 required native S1–S4 slots remain pending 08C/08D; all 24 AC pending appropriate adjudication. No PR, merge, release or 08C implementation in this stage.

## Sprint 08C functional candidate

Implemented fixed S1–S4 in scripts/m06_smoke.py and six discriminating synthetic methods in tests/test_m06_smoke.py; one M06 workflow step and one locale group added. Planned mandatory native observations: 24 slots (4 Ubuntu, 8 macOS, 12 Windows), ten native phase invocations per shell (60 planned), six separate version probes. S1 fixed resolution checked against trusted executable, absent lookup with explicit status; S2 actual cwd identity, relative space-name read, failed missing read, unchanged inventory; S3 native absent/ready observations of owned readiness bytes, retained M04 Worker supervised start, identity, cooperative exit 0 and reap, not six native supervisors. S4 two identical good reads, one syntactically valid incorrect-count contrast, exact textual transport for Bash/Zsh/CMD or typed PowerShell fields, independent Python stdlib JSON/CSV oracle rejects semantic contrast; no universal parser rejection claim. Fixed scripts, private Lab, bounded output/time, exact streams/status, work snapshot excludes atime/runtime cache; no external service or new installation. Git/editor/optional tools documentary, Python/Git optional for learners. No execution evidence claimed by implementation; CI and Codex pending review. Historical 148 methods per runner retained; six new methods imply 154 per runner / 462 projected aggregate, not actual results. All 174 lesson blobs and manifest unchanged; 58 published / 30 planned candidate, 88 IDs, 264 paths, Standard and 0.2.0 intact. All AC pending adjudication, no merge or release.
