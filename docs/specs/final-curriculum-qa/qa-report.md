# Sprint 15B · Semantic QA partial checkpoint 1

[English](qa-report.md) · [Português](qa-report.pt-BR.md) · [Español](qa-report.es.md) · [QA ledger](qa-matrix.json) · [Specification](README.md)

Audit HEAD `37e943ed0fa999314226dd96e5cf208bfa52df61` · Tree `672a115c9a9e899091d707ecc9c1c883913d069a` · Signed main `5efb1615bc86330c8740594371e025d20c4ded6d` · Ruleset 28407104 active / zero bypass. 2026-12-12. Gate B HOLD.

## Coverage

Partial checkpoint, NOT Gate B approval. Full texts of 78/264 files (26/88 entry triads, 29.55%) were inspected in this turn; 186 files/62 triads not read. No final semantic PASS assigned because per-claim compatibility/source reconciliation is still incomplete. M00/M01 complete textual coverage, not final certification. All 88/264 path/blob/mode rows, 120/720 command records/variants, 75 assessment records, eight project rows, 11/87 ordered prerequisite edges are inventoried. Twelve Junior quiz prompts, keys and explanations read in all three locales and typed answers matched (B,D,A,C,D,B,A,C,false,true,7,command -v printf); some source pages still pending. One command intent/six variants and CJ01 catalog record inspected separately, projection review pending. No full audit of M08 pages or remaining assessment records. Three minor observations, no major/blocker established in inspected slice; unknown remainder is HOLD, not a clean audit.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 3/7 | 9/21 | 12 |
| M03 | 2/7 | 6/21 | 15 |
| M04 | 1/9 | 3/27 | 24 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 26/88 | 78/264 | 186 |

## Initial findings

### QA15-001 · MINOR · m04.stop-process

Section: Examples; EN/PT-BR/ES. Observed: PowerShell 5.1/7 owned-job practice label follows explicit instruction to read only on 5.1. Expected: Unambiguous PS7 practice; 5.1 illustration only. Oracle: docs/roadmap.md Sprint 06 closure; CI-06.03; 106/106 required of 108; two PS5.1 illustrations. Minimal proposal: Align label with existing caveat; no code or credit changes.

- `modules/m04/stop-process/README.md` · `e832e60c45eca8fc99c4680cdd8706afb7e09408`
- `modules/m04/stop-process/README.pt-BR.md` · `743b9dbbf9c82ad983f49bce4c8c041e1b10ed2f`
- `modules/m04/stop-process/README.es.md` · `5418df10c7924c4f9d9eb504e8fac17b48300b66`

Status: OPEN_PENDING_DISPOSITION.

### QA15-002 · MINOR · m06.local-app

Section: Expected results / Guided activity; EN/PT-BR/ES. Observed: S3 described as future/planned despite Sprint 08 closed. Expected: Separate learner example from already homologated representative S3 harness, without claiming exact snippets executed. Oracle: docs/roadmap.md Sprint 08 closure; PR #9; push/main 47578859223; 24/24 M06 slots; docs/specs/developer-tools-professional-cli/README.md S3. Minimal proposal: Update temporal wording and evidence reference only; reconcile OBS-08.01 during consolidated review; no reopening historical finding.

- `modules/m06/local-app/README.md` · `93b8a29d71c7055d8bb51bbc25fdc090d0fbae8a`
- `modules/m06/local-app/README.pt-BR.md` · `c210426119b5d01927d6fe710e394a884810349a`
- `modules/m06/local-app/README.es.md` · `b43f70c06b93dc37faee7de517381c8c161324b3`

Status: OPEN_PENDING_DISPOSITION.

### QA15-003 · MINOR · m07.backup-restore-utility

Section: Requirements; EN/PT-BR/ES. Observed: 09B-era planning/future 09C evidence language persists; four P05 native slots labeled planned. Expected: Clearly separate historical planning and homologated representative CI; keep manual learner work and two documentary combinations. Oracle: docs/specs/practical-projects/README.md P05; Sprint 09 closure 7485729636; workflow 47843765700; 40/40 required native project slots. Minimal proposal: Clarify time/status and reference evidence; do not promote manual or documentary examples. Audit remaining projects before deciding consolidated scope.

- `projects/backup-restore-utility/README.md` · `090b4589a3b10cc7ae9643f110c0ff0149a88b9d`
- `projects/backup-restore-utility/README.pt-BR.md` · `e44205f8b68b01643e5d779c4da67f76217b1104`
- `projects/backup-restore-utility/README.es.md` · `0cda4a0a072aec8ddd1c9ffac0072bd393320131`

Status: OPEN_PENDING_DISPOSITION.

## Evidence reused (not rerun)

Sprint14 closure 7658837715, FMA R4 7658487704, RC14-07 7657727106, push/main 49017621626 attempt 1 SUCCESS, jobs 150771381315/150771381034/150771381374, 840/840 and 63/63; 264 curricular SHA/mode, 11 blobs, five pairs, 36 historical scripts/tests; reference pin 432/128/6083711, exact projections, A-B-A, independent reader, 390 schema-only, 27 contextual/51 prior/27 title/36 nested/45 entity negatives, 48 nested extractions, 36 targets/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help; M09 18/48/18/6/6, M08 12/52, 800 PS, 38 Desktop, 4 processes/8 expressions; seven resolved threads. OBS-07.01/08.01/12.01/13.01; CI-06.03; two PS5.1 illustrations; CMD ver/file metadata; scheduling documentary; no WSL/Git Bash/emulator credit; local_only/manual/documentary/unverified, single writer, atime/cache exclusion, synthetic rollback, cooperative deadline, bounded reference grammar.

## Pending work and authorization boundary

Complete remaining 62 triads in 15B, prioritizing R1, then map all claims to exact evidence or documentary status; reconcile all 120/720 and 75 records against localized projections and source IDs, adjudicate prior OBS without reopening closed findings. Update ledger cumulatively, preserve previous observations, add stable IDs for new findings. No 15C until coverage complete and consolidated disposition approved. No arbitrary execution or repeated CI. No curriculum, lock, scripts, specs, roadmap or external changes in this checkpoint. This is a partial assistant review, not independent human sign-off.

## Checkpoint 2 · cumulative continuation

HEAD `c6e9ebc24c1d23f1f90bb188ae9ed19f5bbb71c0` · Tree `ecac376857e3bcf82f671a7ffb22e3149c4fa1d6` · Previous matrix `9960b238537da27f8f0572f1ef599b83aebed6f0` · 2026-12-12 · Gate B HOLD.

Read all 24 previously unread M04 files (eight triads), yielding 102/264 files and 34/88 triads (38.64%); M00/M01/M04 now have full textual coverage, not semantic certification. 162 files/54 triads remain. Verified baseline blob/mode and localized previous/index/next for the new rows; prerequisite links match manifest by inspection, and all local link targets were checked for identity, system-info, error-diagnostics and troubleshooting. Exact per-claim native association remains PENDING. No final semantic PASS; command, assessment and project counts unchanged from checkpoint 1.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 3/7 | 9/21 | 12 |
| M03 | 2/7 | 6/21 | 15 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 34/88 | 102/264 | 162 |

### New findings (MINOR, open)

**QA15-004 · m04.jobs · R1/R3**

Explicit read-only PS5.1 caveat at line 25 followed by imperative combined PowerShell 5.1/7 label at line 27. PS7 practice only; PS5.1 legacy illustration without native credit. Clarify combined label; retain all safety/ownership/timeout and CI caveats; no code or coverage promotion.

- `modules/m04/jobs/README.md:25–27` · `88bf7eaff4d1d2656d544aa41474f2b37cb269a9`
- `modules/m04/jobs/README.pt-BR.md:25–27` · `cd0c5ec415c2166fa46ae357268559531134d46f`
- `modules/m04/jobs/README.es.md:25–27` · `feaa3e4b6b0ed93896660bf5563b42cf842e6d32`

**QA15-005 · M04 · R3/R4**

Eight newly read M04 lessons describe six environments as planned separately, despite closed Sprint 06; exact lesson snippets correctly remain instructional. Distinguish historical planning from completed representative mandatory native evidence, retaining two PS5.1 exceptions and no exact-snippet credit. Clarify temporal wording and link closure in the eight confirmed triads; inspect remaining occurrences before approving consolidated scope; do not change examples or evidence status.

- `modules/m04/processes/README.md:19` · `857a241cec0476bd2a5585e82b84a3d8d4aca368`
- `modules/m04/processes/README.pt-BR.md:19` · `877042409e8333b8edfacf08401ae5f125b6942e`
- `modules/m04/processes/README.es.md:19` · `118ecccd8bd60b49b8e1ed91aca45fa8ac33e3b0`
- `modules/m04/jobs/README.md:19` · `88bf7eaff4d1d2656d544aa41474f2b37cb269a9`
- `modules/m04/jobs/README.pt-BR.md:19` · `cd0c5ec415c2166fa46ae357268559531134d46f`
- `modules/m04/jobs/README.es.md:19` · `feaa3e4b6b0ed93896660bf5563b42cf842e6d32`
- `modules/m04/permissions/README.md:19` · `0ec2a24c3c97708063e742c119166bef75828bcc`
- `modules/m04/permissions/README.pt-BR.md:19` · `f777e6c30844bd9e12cd928edf3fa31645e99614`
- `modules/m04/permissions/README.es.md:19` · `77ed80c5de131b42ea1bc26d95dceabd5923596b`
- `modules/m04/identity/README.md:19` · `ce0676169a1490bd14c827d3cace4fabfab110a8`
- `modules/m04/identity/README.pt-BR.md:19` · `d9e9d1d7538ad8af5a5ea5872adb9962ae565aba`
- `modules/m04/identity/README.es.md:19` · `b5867cf62ef04ac9f8018c97ad9eda791f008c2c`
- `modules/m04/system-info/README.md:19` · `80029a9badaffc851104ae8140fe92523d177514`
- `modules/m04/system-info/README.pt-BR.md:19` · `ea2f5696cd04ad6b875f3083eea5eedb715450f8`
- `modules/m04/system-info/README.es.md:19` · `05e50fee419c89f0f0c7bfea9dc74d5fa09ec4d5`
- `modules/m04/network-diagnostics/README.md:19` · `d4e797f944b6beb146934e8aac36615ead1a32c2`
- `modules/m04/network-diagnostics/README.pt-BR.md:19` · `683f2ea69a91eb0391b08eb94df84d6a07051f8c`
- `modules/m04/network-diagnostics/README.es.md:19` · `cb0e26ebd4eb4856a86291023595d5a14a5e30c5`
- `modules/m04/error-diagnostics/README.md:19` · `e8490897acd2a91be502cf88c97e7cc1e8f77550`
- `modules/m04/error-diagnostics/README.pt-BR.md:19` · `ea44682fed89e5baf2b0d3ea52f316c777ea5cc2`
- `modules/m04/error-diagnostics/README.es.md:19` · `ed49e6da553ed42855c927668a6e5ce672c9a846`
- `modules/m04/troubleshooting/README.md:19` · `00d5c468ce59ad19352764b840bfd5a4ac03f403`
- `modules/m04/troubleshooting/README.pt-BR.md:19` · `2ab06307ad2428f790efa8c25c7d769a576b567e`
- `modules/m04/troubleshooting/README.es.md:19` · `464b00509e5a0f3670ce1efa088e993699eb2066`

Oracle / Oráculo: docs/roadmap.md:47, Sprint 06 closure 7411108247, push/main 47329622119; CI-06.03; 106/106 mandatory of 108, Jobs B and Stop Process B PS5.1 illustration only; PS7 equivalents verified (roadmap:53).

Remaining: all NOT_READ rows listed in ledger, all pending semantic dimensions including 120/720 intents/variants, 75 assessments, eight projects; reconcile OBS-07.01/08.01/12.01/13.01. CI-06.03 confirmed against roadmap lines 47/53 as authorized exception, not reopened; no historical repair or new native credit. No curriculum changes, PR, merge or rerun. Gate B HOLD; no 15C authorization.

## Checkpoint 3 · cumulative continuation

HEAD `ce8efdf52c8f7be5025402f8c189019574bf7291` · Tree `db7c7dbedb82db5f8e333b5d075978485e5f64cb` · Prior matrix `2826e6248d4d7980ca5cec0c43ddfb5f24daf325` · 2026-12-12 · Gate B HOLD.

27 previously unread files (nine triads) inspected, total 129/264 files, 43/88 triads (48.86%); M00–M04 full textual coverage, not final semantic approval. 135 files / 45 triads remain. All 264 curriculum path/blob/modes match the signed baseline. New rows contain section names, initial semantic notes, localized navigation/prerequisite inspection and representative script case locators. Full local-link and per-claim native evidence dispositions remain pending. M02 closure 7317290662, 42 groups/193 fixed commands; M03 closure 7380125111, 42 groups/84 commands/6 nested children and 12 FMA-15 lookup orders. No arbitrary snippets executed or new native credit.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 1/10 | 3/30 | 27 |
| M06 | 1/9 | 3/27 | 24 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 43/88 | 129/264 | 135 |

### New findings (MINOR, open)

**QA15-006 · m03.path-variable · R2/R3**

Spanish line 31 omits the explicit two native lookup orders per tested environment; EN/PT distinguish native fixed cases from manual editor and displayed paths. Equivalent scoped evidence description, without universal or manual snippet credit. Align ES evidence sentence with EN/PT only; preserve manual caveats and code.

- `modules/m03/path-variable/README.es.md:31–31` · `cbb61aa3a32a18c2a978f671a1f85f89c4d3f455`

Oracle / Oráculo: docs/specs/environment-configuration/README.md:9,52,54,78; 12 FMA-15 native lookup orders; closed Sprint05 7380125111; no reopened FMA.

**QA15-007 · m03.aliases · R1/R4**

Line 19 explicitly requires verified noninteractive CMD as in PATH lab; line 25 presents bare m03-probe.cmd without repeating that execution context. Keep the already mandated verified noninteractive transport explicit at the point of invocation; no interactive DOSKEY credit. Clarify line 25 with reference to the verified noninteractive invocation, keeping existing guard and example intent; all three locales.

- `modules/m03/aliases/README.md:19–25` · `948da15aac2a922f00f815a863e964c90c85ff29`
- `modules/m03/aliases/README.pt-BR.md:19–25` · `f31a24d8d909acd69d72e09fb3096946c5a9b5c6`
- `modules/m03/aliases/README.es.md:19–25` · `31f80232df2a0372160e504f3604950f3ba82644`

Oracle / Oráculo: m03.path-variable Examples lines 27/31; docs/specs/environment-configuration/README.md:9,52 (FMA-15); no historical defect reopened.

OBS-07.01/08.01 and OBS-12.01 historical nonblocking status confirmed in roadmap, content disposition pending; OBS-13.01 pending. CI-06.03 retained as authorized limitation. No historical findings reopened. 120/720 command and 75 assessment records and eight project dimensions remain pending, with initial reads unchanged. Gate B HOLD; no 15C authorization.

## Checkpoint 4 · cumulative continuation

HEAD `53738307a0dd3cfb1965a5eda3fdbec7a80485cc` · Tree `14bdaf3edd96d7bd86f429cfaecdd5265824f30c` · Prior matrix `662313eccd1f1108016dbeacbab48da7dc67b72c` · 2026-12-12 · Gate B HOLD.

51 previously unread files (17 triads) inspected; 180/264 files, 60/88 triads (68.18%); M00–M06 full textual coverage, not final semantic approval. 84 files/28 triads remain. All 264 curriculum path/blob/modes match signed baseline. Representative M05 S1–S5 and M06 S1–S4 source locators recorded; 30/30, 68 invocations, six probes, S4 6/6; 24/24, 60 invocations, six probes respectively are historical, not rerun. Scheduling stays documentary; optional GUI/Git/runtime examples not promoted. Full per-claim association and exhaustive links remain pending.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 10/10 | 30/30 | 0 |
| M06 | 9/9 | 27/27 | 0 |
| M07 | 1/8 | 3/24 | 21 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 60/88 | 180/264 | 84 |

### New finding

**QA15-008 · MAJOR · R2/R3 · CMD status**

CMD examples expand %ERRORLEVEL% immediately but neither require its environment variable to be absent nor specify enabled command extensions. In an otherwise trusted disposable child inheriting ERRORLEVEL, displayed status can be unrelated to the command result. Establish dynamic status prerequisites before the observed operation or use a verified status mechanism that distinguishes success/failure; do not print previous inherited values. Separate authorization: clarify/reset the named marker only in disposable CMD before the tested operation, require verified extensions; add focused positive/negative regression only if approved. Check same pattern elsewhere before consolidating scope, no historical finding reopened.

- `modules/m06/tool-discovery/README.md:32–34` · `21b67be3377aa8e347ec2c974f8efe4498eaa5f2`
- `modules/m06/tool-discovery/README.pt-BR.md:32–34` · `3fa8c735fb47289e418cd3a39081268591ff0ba8`
- `modules/m06/tool-discovery/README.es.md:32–34` · `db8118bff51026813c0cab249be476f458335ee3`
- `modules/m06/workspace-layout/README.md:34–36` · `50ffcca5985d7fb1b94e4f8a5dbf8e9e1664932b`
- `modules/m06/workspace-layout/README.pt-BR.md:34–36` · `f0fc8019a54785d50af6860b8522516f21c64f37`
- `modules/m06/workspace-layout/README.es.md:34–36` · `e323c49a91993519b2a941bc642d86c48bfe25a9`
- `modules/m06/reproducibility/README.md:30–30` · `7441e5e7dbce82d6fd81a738a824edf9f262e4bf`
- `modules/m06/reproducibility/README.pt-BR.md:30–30` · `52f79f6139377e786f8cfb27770059e5ea7251aa`
- `modules/m06/reproducibility/README.es.md:30–30` · `c91de366ec6b63663d263a081ff0a477f9867193`

Oracle / Oráculo: Microsoft Learn if documentation, https://learn.microsoft.com/windows-server/administration/windows-commands/if (command extensions and ERRORLEVEL shadowing); m03.environment Examples line 19 (child inherits environment); m05.error-handling Examples lines 40–42 (clears ERRORLEVEL before call). Source inspection only, no native reproduction.

Historical observations reconciled, retained open for separately approved consolidation: OBS-07.01 (7416346426), five confirmed M05 triads with future wording; OBS-08.01 (7427145409), six M06 triads, QA15-002 is local-app subset; OBS-12.01 (7637830586), TM07 Portuguese gender agreement, canonical record 14, projection line 351; OBS-13.01 (7643751257), MI-S01-R3 two successful runners versus completed, canonical record 2 round 2, three projections line 63. Exact paths/blobs/locators and minimal scope in ledger. Targeted M09 reads do not count as full reads. No reopening historical findings. CI-06.03 retained. Remaining 120/720 commands, 75 assessments, eight projects and pending semantic dimensions unchanged; Gate B HOLD, no 15C.

## Checkpoint 5 · cumulative continuation

HEAD `afce7bb5f269a8acc6f958ad667943d1efc80ae3` · Tree `e488d5ca876cb315d6434056c06e97240003cf31` · Prior matrix `9fd5a015415d4f6398b5f4f1ff62203a15fde188` · 2026-12-12 · Gate B HOLD.

21 previously unread files (seven triads) inspected; 201/264 files, 67/88 triads (76.14%), M00–M07 full textual coverage. All eight projects read; 240 sections, 189 local link occurrences resolve, 24 localized prerequisite checks, 216 rubric anchors and 24 sums of 100. P01–P08 representative phase assertions identified in m07_smoke.py; closure 7485729636/run 47843765700: 40/40 slots, 170 calls, six probes, eight documentary combinations, separate P06 three Python groups/nine calls/three probes. No new run or learner certification.

| Module | IDs read | Files read | Pending files |
| --- | ---: | ---: | ---: |
| M00 | 8/8 | 24/24 | 0 |
| M01 | 8/8 | 24/24 | 0 |
| M02 | 7/7 | 21/21 | 0 |
| M03 | 7/7 | 21/21 | 0 |
| M04 | 9/9 | 27/27 | 0 |
| M05 | 10/10 | 30/30 | 0 |
| M06 | 9/9 | 27/27 | 0 |
| M07 | 8/8 | 24/24 | 0 |
| M08 | 0/14 | 0/42 | 42 |
| M09 | 1/8 | 3/24 | 21 |
| Total | 67/88 | 201/264 | 63 |

QA15-003 consolidated across all eight projects (lines 23–25 in each locale), plus P06 line 46; same MINOR, not seven new findings. Preserve manual and documentary limits.

QA15-008 MAJOR expanded: direct percent-expansion examples in M00 exit-status, M02 filter-text, M04 jobs/stop-process/error-diagnostics and explicit M08 CMD variant, in addition to previous three M06 triads (nine triads/27 files). Targeted screening of all 88 English paths, relevant localized lines and canonical records. P06 and CJ01/CM01/TJ05 advice separately identified; shared CMD outcome in 93 variants is a common wording review, not 93 defects. M05 error-handling clears marker; no native reproduction.

- `modules/m00/exit-status/README.md:19–19`
- `modules/m02/filter-text/README.md:51–51`
- `modules/m04/jobs/README.md:23–23`
- `modules/m04/stop-process/README.md:23–23`
- `modules/m04/error-diagnostics/README.md:23–23`
- `command-reference/scripting-control/README.md:162–168`

### New QA15-009 MINOR

The two documentary PowerShell variants explicitly read native LASTEXITCODE as Int32, but inherited ps outcome text describes cmdlet success/error records, ErrorAction Stop and False Boolean rather than interpreting native status. Intent/explanation correctly distinguish them. Outcome specific to immediately preceding fixed native command and program-defined exit code; distinguish cmdlet $? separately. Clarify canonical outcome for these two variants without weakening general cmdlet guidance or modifying documentary status. Assess schema/rendering impact before separately authorized change.

`command-reference/scripting-control/README.md:169–181` · `73f565ec590d92ad804ec184d497a4a4da42bad8` · `curriculum/command-catalog.json /records/106/variants/4,5` · `/outcomeDescriptions/ps`.

63 unread files/21 triads (M08 42, M09 21). Two canonical intents/12 variants initially read, second targeted three projection blocks; three assessment fields inspected, no complete additional assessment acceptance. Eight projects text/phase review done, final semantic approval pending; no complete per-claim evidence or exhaustive all-locale scan. Four OBS and CI-06.03 retained. All 264 curriculum SHA/modes match baseline. Gate B HOLD, no 15C.

## Checkpoint 6 · canonical Command Reference confrontation

HEAD `2e10cd0367c44085e6ac91b526e568e4176688e6` · Tree `0bf570e36972dcc2dd01b21aee80cd8cc2ce55db` · Prior matrix `ddefa95e28958816c67813a0e2e60a70a664bfbf` · 2026-12-12 · Gate B HOLD.

All 42 M08 projection files compared: reconstructed and matched entire generated Operations sections from canonical localized fields and variant fields, ignoring final whitespace; four headings, objectives, scope, local link targets and expected neighbor links checked. No operation mismatch, 453 local link occurrences resolved. Canonical 120 intents, 720 unique variants, Evidence Map 720/720 identity/environment/syntax/status/credit matches; 720 example=syntax and effect matches; all source IDs exist. Status: 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Native historical adjudication command/run/job/commit/oracle/decision fields match 24/24, 20 from run 48083642831 and four from 48214033410. No log reread or execution, no new credit.

| Category | Intents | Variants | Projections | Local links |
| --- | ---: | ---: | ---: | ---: |
| m08.command-discovery | 8 | 48 | 3/3 | 27 |
| m08.filesystem-navigation | 12 | 72 | 3/3 | 33 |
| m08.file-management | 10 | 60 | 3/3 | 33 |
| m08.file-search | 8 | 48 | 3/3 | 30 |
| m08.text-processing | 10 | 60 | 3/3 | 36 |
| m08.streams-pipelines | 8 | 48 | 3/3 | 33 |
| m08.environment-config | 8 | 48 | 3/3 | 36 |
| m08.process-job-control | 8 | 48 | 3/3 | 33 |
| m08.permissions-identity | 8 | 48 | 3/3 | 30 |
| m08.system-resources | 8 | 48 | 3/3 | 27 |
| m08.network | 8 | 48 | 3/3 | 27 |
| m08.archive-integrity | 8 | 48 | 3/3 | 27 |
| m08.scripting-control | 8 | 48 | 3/3 | 42 |
| m08.developer-workflows | 8 | 48 | 3/3 | 39 |
| Total | 120 | 720 | 42/42 | 453 |

QA15-008: 93 shared CMD outcome consumers, explicit variant record 106/3 already identified. QA15-009: 206 shared PS outcome consumers, explicit variants 106/4 and 106/5 confirmed; neither count is a defect count. Preserve correctly scoped descriptions. QA15-010 and QA15-011 are MINOR conditional/documentary precision findings.

### QA15-010 · MINOR · R1/R2

CMD set CLI_DEMO and set CLI_ are prefix queries, not exact-name allowlist checks. The isolated fictional fixture identifies two variables but does not explicitly exclude other matching names; read-env also asks to distinguish missing from empty without stating the CMD exercise limitation. Conditional scope gap, not evidence of actual secret disclosure.

Require preverified exclusive fictional prefix set (or exact-name guarded access), preserve no-real-data rule, and distinguish the CMD missing/empty limitation.

Clarify two CMD variants and fixture preconditions in the canonical record; retain documentary/none; regenerate three projections only after separate approval. No real environment inspection.

Oracle: Microsoft Learn set command, https://learn.microsoft.com/windows-server/administration/windows-commands/set_1 (prefix listing and set NAME= removal); M03 environment child inheritance; P03 explicit allowlist, fixed fictional fixture and CMD missing/empty distinction.

`command-reference/environment-config/README.md:52–58` · `0a0e8df7afd91abf5223fcafff411798193b0bb5`

`command-reference/environment-config/README.md:217–223`

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/56/variants/3`, `/records/59/variants/3`.

### QA15-011 · MINOR · R2/R3

All six optional git status --short variants are labelled read only, but git status can refresh and write cached index stat metadata by default. Isolated disposable repository and no-network restriction remain; no observed mutation in this audit.

Distinguish working-tree/staged-content inspection from optional index metadata refresh; do not promise byte-level no-write behavior.

Clarify canonical effect and caution for this intent only; evaluate an explicit no-optional-locks invocation separately if required, without claiming absolute no-write; preserve optional/documentary/none and regenerate projections only when authorized.

Oracle: Git official documentation https://git-scm.com/docs/git-status (BACKGROUND REFRESH) and https://git-scm.com/docs/git (--no-optional-locks); source canonical effectCode read/sideEffects read, fixed isolated repo. No execution.

`command-reference/developer-workflows/README.md:184–237` · `65df524fc2c5a661107d43c653cadec9aafca2dd`

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/115/effectCode`, `/records/115/effect`, `/records/115/caution`, `/records/115/variants`.

Coverage is deliberately separated: 201/264 FULL_TEXT_READ (67 triads, M00–M07 plus prior M09 quiz); 42/264 FULL_PROJECTION_COMPARED (14 M08 triads); 243/264 read or compared (81/88); 21/264 (seven M09 triads) still neither fully read nor compared. Legacy unreadFiles=63 means not FULL_TEXT_READ. Exact generated projection equivalence is not independent semantic parity. Canonical summaries reviewed, no final semantic acceptance. 75 assessment records, eight project final dispositions, individual evidence/semantic acceptance and full localized semantic review remain pending. Gate B HOLD; no 15C. Four OBS and CI-06.03 preserved.

## Checkpoint 7 · canonical assessment projection comparison

HEAD `4c21445b22972a85c5da9f4e1d7059d6d495df6c` · Tree `245d7a6ebc43a9babd5d4159943f6159972034a4` · Parent `2e10cd0367c44085e6ac91b526e568e4176688e6` · Prior matrix `fb799780d610509bc426b8af0b4ef5c79d1363dd` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid, tree `2fe58829b13568bf1771e3ca72e6ddbe78633203`; Ruleset 28407104 active, zero bypass actors, current user never, squash only. Three 15A specifications consulted; 264 curricular SHA/modes still match baseline.

Reconstructed entire text of all 24 M09 pages in read-only JavaScript from pinned manifest, catalog and inspected renderer rules; 24/24 exact text matches (21 newly compared, three junior quiz pages previously read). 681 local link occurrences in matched projections, 173 canonical source occurrences (61 unique IDs), 519 localized source destinations, none missing. Ownership/source/path ledger matches 75/75. No repository validator/test, example or native execution.

| Group | Records | Exact pages | Checks |
| --- | ---: | ---: | --- |
| Quiz | 36 | 9/9 | 12/12/12; 24 choice, 6 Boolean, 6 exact text; 36 typed answers |
| Challenge | 12 | 3/3 | 4/4/4; 12 rubrics total 100 with critical veto; 18 planned-native, 54 documentary slots, zero native credit |
| Technical | 24 | 3/3 | 8/8/8; four C/J/V/S anchors per item |
| Mock | 3 | 9/9 | 30/45/60 min exact agenda totals, nine rounds with four anchors each |
| Total | 75 | 24/24 | 27 technical/mock local_only/manual/documentary/unverified/zero credit |

Catalogs: assessment `16735c1a0665f9983ebc54307837da562033df5a`, interview `e8ad6bd834473102b46eec2039fc425a5f8e9aae`, mock `617b883336ed645dfdbaaee1564a1962e23e6ebc`. Matrix records retain canonical JSON pointers and localized blob/record anchors. English prompt/answer/solution summaries and selected risk contexts reviewed: exact status versus streams, CMD shadowing advisory CJ01/CM01/TJ05, PS native versus cmdlet, typed JSON/CSV, independent byte/digest oracles, owned lifecycle, no-write repeat and historical credit limits. No newly confirmed finding in this bounded pass; QA15-001–011 remain open (one MAJOR QA15-008, ten MINOR); earlier conversational count of 11 MINOR was incorrect, no severity changed. Four OBS and CI-06.03 preserved; no new direct expansion defect established in M09.

Coverage: 201/264 FULL_TEXT_READ (67 triads), 63/264 FULL_PROJECTION_COMPARED only (21 triads), 264/264 read or compared (88/88); legacy unreadFiles=63 means not FULL_TEXT_READ. Exact generated projection equality is not independent semantic parity. Final semantic acceptance remains zero; all 75 assessments, 120/720 command records, eight projects and 88 entry dispositions require individual semantic/evidence adjudication; no historical log reread or new native credit. Gate B HOLD; no 15C.

## Checkpoint 8 · Individual assessment semantic adjudication

HEAD `bd338bdf9a166df5053c6ccc8d12e7075130900a` · Tree `bba41b2731909f69a5aa43f1c4dc82beca0b334f` · Parent `4c21445b22972a85c5da9f4e1d7059d6d495df6c` · Prior matrix `e7869345a6dd5f1b283a70ee0be020779b655f01` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0 · current user never.

All 75 individual canonical records and nine mock rounds inspected; EN/PT-BR/ES prompts, solutions/answers, distractors or rubric/anchors, errors and follow-ups reviewed as applicable. Reused checkpoint7 exact projections, ownership and source links. Targeted English source excerpts and TS06 anchor, not an independent full reread of all source locales. Each matrix record has ID-specific rationale, canonical JSON pointer, localized projection blobs/anchors and relevant source paths/blobs/lines. Owner prerequisites and independent difficulty/seniority retained; entry-level final adjudication remains pending.

| Kind | Reviewed | PASS | HOLD | PENDING |
| --- | ---: | ---: | ---: | ---: |
| Quiz | 36 | 34 | 2 | 0 |
| Challenge | 12 | 10 | 0 | 2 |
| Technical interview | 24 | 24 | 0 | 0 |
| Mock | 3 | 3 | 0 | 0 |
| Total | 75 | 71 | 2 | 2 |

QA15-012 MINOR: QJ03 answer A is correct, but explanation says executable instead of command name; source command-anatomy:15 explicitly distinguishes aliases/built-ins. Canonical /records/2/explanation, Junior quiz line 175 EN/PT-BR/ES. Keep A. QA15-013 MAJOR: QS06 option C omits cooperative request in full supervised lifecycle, while prompt is ambiguous with natural finite completion and explanation claims phases checked. Source local-app:15,19,44,60 and contrasting TS01/MI-S01-R2. Canonical /records/29/prompt, /options/2/text, /explanation; Senior quiz lines 90–95,185–187 EN/PT-BR/ES. Clarify scope and contemporaneous request only when required. No runtime failure claimed. Preserve all QA15-001–011, four OBS and CI-06.03. Totals two MAJOR, eleven MINOR.

QA15-008: CJ01 and CM01 remain PENDING because immediate ERRORLEVEL guidance does not specify the capture mechanism and prerequisites. TJ05 is conceptual PASS, expressly requiring correct expansion context; advisory retained, no new direct percent-expansion defect claimed. Historical smoke source lines 137–150 enables extensions, disables delayed expansion and clears ERRORLEVEL before fixed operations; no reopening of historical evidence. QA15-009: CJ01 cmdlet $? versus CM01 native LASTEXITCODE and TJ05 distinction correct; M08 finding remains. CS01 fixed cat/car digests match historical smoke constants and independent comparison assertions (22–23,233–240,324–336); content PASS, planned-native/unverified/zero credit remains. Nine mock rounds have individual candidate PASS; no new native credit.

71 candidate individual assessment-content PASS, not independent final acceptance of the corresponding curriculum entries, projects, native claims or Gate B. 2 HOLD and 2 PENDING; 88 entry dispositions, 120/720 command records, eight projects and independent source-locale/per-claim evidence review remain pending. 264/264 read or compared remains 201 FULL_TEXT_READ + 63 FULL_PROJECTION_COMPARED. No example, repository validator, test or historic job executed/rerun; no historic log reread. Gate B HOLD; no 15C.

## Checkpoint 9 · Command semantic adjudication, block 1

HEAD `335ccbac3642ae78582293d24ebde6dae51f8747` · Tree `791e103c6580a95d36ef04752faa323e4105a966` · Parent `bd338bdf9a166df5053c6ccc8d12e7075130900a` · Prior matrix `3caba8a3c6b0fc555e7413c93e1a9370b4553156` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid; tree `2fe58829b13568bf1771e3ca72e6ddbe78633203`; Ruleset 28407104 active, bypass 0, current user never.

Reviewed 32/120 intents and 192/720 variants individually, command-discovery (8), filesystem-navigation (12), archive-integrity (8) and records 56,59,106,115. EN/PT-BR/ES intent, explanation, title, fixture, effect and caution read; each variant has specific rationale, pointer and pinned projection anchor. Targeted EN source excerpts and official documentation; other nominal source bindings inherited, not independently reread. No structural reconstruction, examples, validators, native execution or historical log reread.

Intents: 17 PASS / 6 HOLD / 9 PENDING. Variants: 153 PASS / 18 HOLD / 21 PENDING.

| Category | Reviewed intents | Intents PASS/HOLD/PENDING | Variants PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.command-discovery | 8 | 4/1/3 | 43/1/4 |
| m08.filesystem-navigation | 12 | 10/0/2 | 65/0/7 |
| m08.environment-config | 2 | 0/2/0 | 8/4/0 |
| m08.archive-integrity | 8 | 3/1/4 | 34/4/10 |
| m08.scripting-control | 1 | 0/1/0 | 3/3/0 |
| m08.developer-workflows | 1 | 0/1/0 | 0/6/0 |

QA15-014 MINOR: doskey /macros lists all current console macros; new disposable shell alone does not establish fictional-only aliases; require isolated console or read-only documentary treatment. QA15-015 MINOR: record 96 PT-BR/ES compressed terminology contradicts four uncompressed TAR -cf variants; correct only localized title/intent/effect, no syntax/evidence change. QA15-010 expanded within record 56 to PowerShell 5.1/7 version-specific empty versus absent; no duplicate. QA15-008 HOLD 106/3; QA15-009 HOLD 106/4–5; QA15-011 HOLD 115 all six. Shared 93 CMD/206 PS outcomes remain advisory counts, not separate defects. Existing QA15-001–013, four OBS and CI-06.03 preserved; totals 2 MAJOR, 13 MINOR.

24/24 inherited native variants scope inspected: 20 from 48083642831 and 4 from 48214033410. TAR translation HOLD does not invalidate exact historical A1 result. CMD compute/verify uses shared digest invocation and independent comparison, not mismatch exit; PS literal abc/abd scope no missing evaluation. Preserve 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. Unverified placeholders and unresolved transitions/lookup remain PENDING. Remaining 88 intents/528 variants not individually reviewed; all prior assessment dispositions and project/entry pending states preserved. Gate B HOLD, no 15C.

## Checkpoint 10 · Command semantic adjudication, block 2

HEAD `cbd72d0dcac9ee3a33c822ea59919b20f8fd281f` · Tree `2250a0b7b5ab9db5ee4b63671bf97235a15fe172` · Parent `335ccbac3642ae78582293d24ebde6dae51f8747` · Prior matrix `f551f7078fe8a12a422ff65435ad06c922431cd5` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Reviewed: 36/120 · 216/720 (records 20–55). Intents: 16 PASS / 3 HOLD / 17 PENDING. Variants: 166 PASS / 9 HOLD / 41 PENDING.

| Category | Reviewed | Intents PASS/HOLD/PENDING | Variants PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.file-management | 10 | 7/2/1 | 49/7/4 |
| m08.file-search | 8 | 2/1/5 | 29/2/17 |
| m08.text-processing | 10 | 5/0/5 | 55/0/5 |
| m08.streams-pipelines | 8 | 2/0/6 | 33/0/15 |

Cumulative candidate: 68/120 · 408/720. Intents: 33 PASS / 9 HOLD / 26 PENDING. Variants: 319 PASS / 27 HOLD / 62 PENDING. Remaining: 52/120 · 312/720.

### Findings and proposed disposition

#### QA15-016 · MINOR · R2

Prior fictional bytes lack explicit compatible encoding and final newline; append can join the prior record. Require compatible encoding and empty file or prior final native newline before claiming a new record.

Oracle: m02.redirection:15,25,29; m02.encoding:15,25; https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/23` · variants 0–5.

#### QA15-017 · MINOR · R2

XCOPY /E /I omits hidden/system files without /H; link-free tree does not exclude them. Bound fixture to ordinary visible non-system entries; compare membership, empty directories and bytes.

Oracle: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/xcopy (/h)

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/25` · variants 3.

#### QA15-018 · MINOR · R2

BSD find -mtime -1 rounds positive elapsed ages up to full 24-hour periods; recent files can be excluded. Specify BSD-specific elapsed-time predicate and controlled timestamp contrast; no GNU/BSD equivalence claim.

Oracle: https://man.freebsd.org/cgi/man.cgi?apropos=0&arch=default&format=html&manpath=macOS+27.0&query=find&sektion=1 (-mtime)

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/34` · variants 1–2.

2 MAJOR · 16 MINOR · 0 BLOCKER.

### Scope and limitations

Canonical EN/PT-BR/ES fields, 216 fixed variants, 12 pinned projections and 12 targeted English source lessons; checkpoint6 exact comparison reused. Candidate PASS is not native verification or independent Gate B acceptance. All 205 documentary and 11 unverified statuses preserved; no execution, validators, tests, historical log reread or new credit. All previous 15 findings, four OBS, CI-06.03, assessment/project dispositions and historical evidence preserved. No curricular correction or 15C.

## Checkpoint 11 · Command semantic adjudication, block 3

HEAD `4ad0ee9ea420dd88b7d5ab78dac72981d82cf955` · Tree `3af018ecd23c190f8654939a521330b3c693b229` · Parent `cbd72d0dcac9ee3a33c822ea59919b20f8fd281f` · Prior matrix `ae564d3bc55846fe1d32426a0e8c105457bea5eb` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Reviewed: 30/120 · 180/720 (57,58,60–87). Intents: 9 PASS / 3 HOLD / 18 PENDING. Variants: 113 PASS / 11 HOLD / 56 PENDING.

| Category | Reviewed | Intents PASS/HOLD/PENDING | Variants PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.environment-config | 6 | 2/1/3 | 23/3/10 |
| m08.process-job-control | 8 | 0/2/6 | 12/8/28 |
| m08.permissions-identity | 8 | 6/0/2 | 44/0/4 |
| m08.system-resources | 8 | 1/0/7 | 34/0/14 |

Cumulative candidate: 98/120 · 588/720. Intents: 42 PASS / 12 HOLD / 44 PENDING. Variants: 432 PASS / 38 HOLD / 118 PENDING. Remaining: 22/120 · 132/720.

### QA15-019 · MINOR · R1/R2

Empty inherited PATH creates an empty trailing search component contrary to excluding current directory. Require verified nonempty trusted PATH with no empty/relative entries, or separately bounded list.

Oracle: m03.path-variable:15,19,23,25,41; https://manpages.ubuntu.com/manpages/trusty/man1/bash.1.html (PATH null component); analogous Zsh colon-list syntax.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/61` · variants 0–2.

### QA15-020 · MINOR · R1/R2

General list includes other visible processes; linked M04 restricts live inspection to own training shell or finite owned child. Redaction does not restrict collection. Distinguish documentary list or constrain live isolated owned targets.

Oracle: m04.processes:15,19,23,33,37,41; canonical fixed commands; no observed disclosure.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/64` · variants 0–5.

### QA15-021 · MINOR · R2/R3

Receive-Job without Keep consumes cached output, contrary to read-only effect. Describe consumption and retention with Keep; retain completed-job identity and cleanup.

Oracle: m04.jobs:27,31,39; https://learn.microsoft.com/en-gb/powershell/module/microsoft.powershell.core/about/about_jobs?view=powershell-5.1 ; https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_jobs?view=powershell-7.6

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · `/records/70` · variants 4–5.

2 MAJOR · 19 MINOR · 0 BLOCKER.

### Scope and limitations

Canonical EN/PT-BR/ES fields and 180 variants read; ten pinned EN source lessons targeted; exact checkpoint6 projections and anchors reused, not independent localized source acceptance. 164 documentary, 14 unverified, 2 unavailable unchanged. PS5.1 historical job-B illustration preserved; 24 native scopes unchanged. PID lifetime, profile/history isolation, timeout/cleanup, runtime compatibility and units remain pending where marked. No execution, validator, tests, log reread, new credit, curriculum changes or 15C. All 18 prior findings preserved.

## Checkpoint 12 · Command semantic adjudication, block 4

HEAD `0b3eb7e013ef1537b84f64b1ac033c572fbddd1c` · Tree `923cfa2e0341bfc7ea4fdfe0bce850cce8537bb5` · Parent `4ad0ee9ea420dd88b7d5ab78dac72981d82cf955` · Prior matrix `138b1120cd68770e74d6f6ad21a01d808d16a8f3` · 2026-12-12 · Gate B HOLD.

Main `5efb1615bc86330c8740594371e025d20c4ded6d` verified/valid · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Ruleset 28407104 active · bypass 0.

Reviewed: 22/120 · 132/720 (88–95,104,105,107–114,116–119). Intents: 0 PASS / 8 HOLD / 14 PENDING. Variants: 15 PASS / 42 HOLD / 75 PENDING.

| Category | Reviewed | Intents PASS/HOLD/PENDING | Variants PASS/HOLD/PENDING |
| --- | ---: | ---: | ---: |
| m08.network | 8 | 0/5/3 | 0/29/19 |
| m08.scripting-control | 7 | 0/1/6 | 9/6/27 |
| m08.developer-workflows | 7 | 0/2/5 | 6/7/29 |

Cumulative candidate: 120/120 · 720/720. Intents: 42 PASS / 20 HOLD / 58 PENDING. Variants: 447 PASS / 80 HOLD / 193 PENDING.

### QA15-022 · MINOR · R1/R2

General local inventories are documentary but M08 permits read-only local inspection while linked M04 restricts these activities to fictional records and prohibits unfiltered live inventories. Clarify reference-only versus separately authorized scoped diagnostics; no observed disclosure.

Oracle: m04.network-diagnostics:15,21,23,25,29,37; canonical records 88–91,94.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 88–91,94 · 29 variants.

### QA15-023 · MINOR · R2/R3

Failure branches emit FAILED without explicitly retaining or propagating original status. M05 requires preserving failure evidence. Label branch-only example and distinguish handled outcome from propagated status; exact oracle if propagation is taught.

Oracle: m05.error-handling:15,21,26–32; fixed record 110.

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 110 · 6 variants.

### QA15-024 · MINOR · R1/R2

Diff disables external diff/textconv but not configured pager; M06 explicitly disables pager and fixture says no external helpers. Align no-pager or explicit verified configuration; preserve optional status and no blanket no-write claim.

Oracle: m06.git-cli-context:19,27,36,40; https://git-scm.com/docs/git ; https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 116 · 6 variants.

### QA15-025 · MINOR · R2

CMD ver reports Windows OS version, not independent shell executable version. Label as OS metadata proxy and separately verify executable/version if needed.

Oracle: m06.reproducibility:15; m04.system-info:25; https://learn.microsoft.com/windows-server/administration/windows-commands/ver

`curriculum/command-catalog.json` · `a76c60380bf19cf6bf9ee4f518081494d71366b5` · records 119 · 1 variants.

2 MAJOR · 23 MINOR · 0 BLOCKER.

### Scope and limitations

Canonical EN/PT-BR/ES fields and 132 variants read; targeted excerpts of 13 pinned EN source lessons; checkpoint6 exact projections and anchors reused, not independent source-locale acceptance. 119 documentary and 13 unverified preserved. All prior 21 findings, four OBS, CI-06.03 and 24 historical native scopes preserved. No execution, validator, tests, log reread, new credit, curriculum changes or 15C.

### Residual dimensions before Gate B

88 entry-level final dispositions and eight projects remain pending; four assessments (2 HOLD, 2 PENDING); 20 HOLD and 58 PENDING intents, 80 HOLD and 193 PENDING variants. All 120/720 individually examined, but 63 pages projection-only; semantic parity, prerequisite progression, navigation/terminology, source-locale/per-claim evidence reconciliation, and exact finding locators and proposed dispositions still require consolidation. No implicit waiver of unknown material claims; Gate B HOLD. Independent final review belongs to its separately authorized stage.

## Checkpoint 13 · Projects and residual assessments

Candidate dispositions only. Read the immutable checkpoint-12 matrix together with [checkpoint-13 delta](qa-checkpoint-13.json); the delta supersedes only the selected review statuses. All 24 project path/blob/mode matches and 12 assessment projection occurrences confirmed. Reused prior full-text trios, exact projections and fixed historical assertions; targeted English review, not new independent locale audit.

All eight projects: HOLD (QA15-003 chronology, already expanded to 24 pages; P06 also QA15-008 conditional CMD capture; P07 related QA15-025, no new native contrast). Four residual assessments: QJ03 HOLD QA15-012; QS06 HOLD QA15-013; CJ01 and CM01 change PENDING to HOLD QA15-008. Effective totals: projects 0 PASS / 8 HOLD / 0 PENDING; assessments 71 PASS / 4 HOLD / 0 PENDING. No new finding; 2 MAJOR, 23 MINOR, 0 BLOCKER.

Gate B HOLD. Remaining: command 20 HOLD/58 PENDING, variant 80 HOLD/193 PENDING, 88 entry dispositions, 63 projection-only source pages and consolidated findings. Project and assessment HOLD are not resolved. No new execution, native credit, curriculum change or 15C.

## Checkpoint 14 · M08 residual reconciliation

Read the immutable base and checkpoint-13 delta with [checkpoint-14 delta](qa-checkpoint-14.json). All 78 residual intents and 273 residual variants received a candidate disposition. Pinned 42 reference projections and 42 linked source paths matched; catalog/evidence map unchanged. 121 PENDING variants changed to candidate PASS (53 explicit non-executable limitations and 68 documentary illustrations), 8 to HOLD; 64 remain PENDING. All 447 prior PASS variants and 42 prior PASS intents preserved.

Effective totals: 74 PASS / 24 HOLD / 22 PENDING intents; 568 PASS / 88 HOLD / 64 PENDING variants. New QA15-026 MINOR covers records 0/113, 4 Windows lookup variants (candidate discovery versus trusted application resolution). Existing QA15-017 linked to two PowerShell tree-copy variants; QA15-001/004 linked to two PS5.1 job variants. 26 open findings: 2 MAJOR, 24 MINOR, 0 BLOCKER. No native credit change.

Gate B HOLD. Remaining PENDING require targeted source/fixture/status oracles, especially visibility, CMD semantics, platform metadata, resolver/loopback boundaries, argument/loop predicates and layout. 88 entry dispositions, 63 projection-only pages, eight project HOLD, four assessment HOLD, consolidated findings and independent sign-off remain. No fixes or workflows.

## Checkpoint 14B · M08 final residual candidate dispositions

22 PENDING intents plus three existing HOLD intents with residual variants, all 64 variants adjudicated: 27 candidate PASS and 37 HOLD; 0 PENDING. Effective M08: 83 PASS / 37 HOLD / 0 PENDING intents and 595 PASS / 125 HOLD / 0 PENDING variants. All previously adjudicated variants preserved.

Read base, deltas 13 and 14, then [14B](qa-checkpoint-14b.json). QA15-027 search visibility/membership, QA15-028 CMD inherited variable expansion, QA15-029 legacy OSVersion caveat, QA15-030 loop variable session effect; all MINOR. Extend existing QA15-019 Windows PATH, QA15-014 DOSKEY console history and QA15-022 offline/live scope. 30 open findings: 2 MAJOR, 28 MINOR, 0 BLOCKER. Microsoft documentation and pinned source excerpts distinguish fixed documentary examples from native evidence.

Gate B HOLD. No new execution or credit. Final entry dispositions, source-locale parity, navigation, prerequisites, finding consolidation and independent sign-off remain; project/assessment HOLD unchanged. No fixes or workflows.


## Checkpoint 15 · Partial entry adjudication and ledger reconciliation

Source `5ace4f89db5952ff89f9d6bae3508cce14169f6e` · tree `77735cfa0a14aec8665b0fff20b2276899a3653f` · [qa-checkpoint-15.json](qa-checkpoint-15.json).

Immutable ledger and deltas 13/14/14B reconciled by ID; 264/264 path/blob/mode matches against current and signed baseline trees; 10 modules, 88 entries, all 11 module and 87 entry edges matched the pinned manifest nominally. All six original artifact blobs and rule 28407104 unchanged. Effective statuses: intents 83 PASS/37 HOLD; variants 595 PASS/125 HOLD; assessments 71 PASS/4 HOLD; projects 8 HOLD. Original variant statuses: 643 documentary, 51 unverified, 2 unavailable, 24 native-verified. No new credit.

Full localized review of m00.terminal-concepts (candidate PASS) and m09.quiz-junior (HOLD QA15-012, referenced source dimensions still pending); six pages, 72 local link occurrences, no missing targets. Representative M00 smoke sources and prior closure distinguished from literal examples; no historical logs reread. Junior quiz 3 formerly projection-only pages read; 60 remain. Entry candidates 1 PASS/1 HOLD/86 PENDING. All 30 original findings indexed with original records and provenance (2 MAJOR, 28 MINOR, 0 BLOCKER); final exact scope/dependency consolidation remains pending; no new finding or waiver. Three specifications read; report headings and residual sections inspected, not independent full report acceptance.

Gate B HOLD. Remaining: 86 entry dispositions, 60 projection-only pages, residual source-claim and semantic graph/navigation review, exact findings consolidation and pending dimensions. Preserve all earlier HOLD, advisories and independent 15D. No curriculum changes, execution, CI, PR or 15C.

## Checkpoint 15B residual — partial candidate (2026-12-15)

Source `68745c86609e5c208b3ee8e3391a57803392491d`, tree `968bc5f536b0dd97dba99d759aa95393a4168bd9`; previous checkpoint 15 immutable. Gate B **HOLD**. All 264 paths/blob/modes reconciled, prior 11 module and 87 entry edges and all record statuses retained. Entry dispositions: 7 PASS, 39 HOLD, 42 PENDING. Locales: 21/117/126. M00 six new documentary candidate PASS, exit-status HOLD QA15-008; 141 additional local link occurrences, zero missing targets. M08 42 distinct localized prose reviews using prior exact projections, not independent full reads. M09 15 complete independent projection-page reads and six targeted pages; prior quiz-junior is historically FULL_TEXT_READ, so the 63 projection flags have 48 independent full reads remaining, rather than treating that prior trio as projection reads. 30 prior findings normalized with pinned locators; QA15-015 category terminology extension; new QA15-031 MINOR localized mock model answer wording (2 MAJOR, 29 MINOR total). OBS-07.01/08.01 chronology reconfirmed without reopening. Source-locale claims, semantic prerequisites, anchors, remaining full reads and minimum correction scope still pending. No new native credit, no tests or curriculum changes. See `qa-checkpoint-15b.json`.

Historical locator clarification: QA15-030 M05 loops oracle contained a malformed 36-character blob reference. Actual pinned path and text at lines 15, 19, 21, 54, 58 verified; correct blob `74374a91f6a8ea6ac998ccad77bbb11be11c174d`. Original ledger preserved; no curriculum drift or new curriculum finding.

## Checkpoint 15C residual (Sprint 15B) - 2026-12-15

Source HEAD `82eef19e73a5a8527aff58ad5b04704f77b071a2`, tree `8b99cad972ab335518c5cf118de955e4bd280df7`; checkpoint 15B remains immutable. 34 previously PENDING lessons now candidate PASS on reused pinned trilingual full-text reviews, targeted English review, localized link checks and representative/documentary evidence boundaries. Cumulative: 41 PASS candidate, 39 HOLD, 8 PENDING; 123/117/24 locale dispositions. 2184 cumulative local-link occurrences; zero missing in examined scope. All 48 residual projection pages retrieved and checked, but independent full semantic reading remains pending (48); no new independent full-read credit. Source-locale identity crosswalk covers 120 intents, 720 variants, 75 assessments, nine mock rounds and 87 prerequisite edges. 31 candidate finding scopes indexed, final consolidation pending; 2 MAJOR and 29 MINOR retained, including QA15-015 extension, QA15-031 and corrected QA15-030 locator. All prior records, project HOLD, historical OBS/CI limitations and zero new native credit preserved. Gate B HOLD; no separate acceptance candidate or authorization for Sprint 15C corrections. Independent Sprint 15D preserved.

## Checkpoint 15D residual (Sprint 15B, not independent Sprint 15D)

Partial candidate disposition: four M08 categories (filesystem navigation, text processing, streams/pipelines and permissions/identity) and Quiz Mid-level PASS; Senior mock HOLD for a candidate QA15-031 scope extension (exit-code wording versus typed payload status); Junior mock and technical questions remain PENDING. Cumulative 46 PASS candidates, 40 HOLD, 2 PENDING (138/120/6 locales). Of 48 residual projection pages, 12 had full-content review, one strict independent raw full read and 11 lossless indexed presentations; 47 still require strict independent raw full reads, including 36 not yet full-content reviewed. Nine already-credited M09 raw rereads add no residual credit. Targeted three-locale source reconciliation for the four command categories and 12 mid quizzes recorded; global claim-level, semantic prerequisite and anchor verification incomplete. All 31 findings (2 MAJOR, 29 MINOR), existing QA15-015/030/031 scopes and OBS/CI advisories preserved; final finding consolidation not completed. M05 script-basics planning wording is an unadjudicated observation. Record dispositions, 264 curricular path/blob/mode matches, 88 trios, 120 intents, 720 variants, 75 assessments, eight projects, 2184 prior local-link occurrences and 87/11 nominal edges retained. Zero new native credit; no curricular changes, tests, CI invocation, PR, merge, repin, release or integration. Gate B HOLD; no acceptance candidate or start of Sprint 15C, independent 15D or 15E.

[Evidence supplement](qa-checkpoint-15d.json).

## Checkpoint 15E residual (Sprint 15B, not Sprint 15E closure)

Candidate adjudication complete for 88/88 entries: Junior mock PASS after three-round targeted source-locale review; Technical Questions HOLD (24 questions read in three locales, QA15-015 downstream reference label and incomplete per-claim source review). Cumulative 47 PASS candidates, 41 HOLD, 0 PENDING (141/123/0 locales). Nine new independent raw full projection reads (Technical Questions, Network, Archive & Integrity, all three locales); 38 remain, 27 not full-content reviewed and 11 previously indexed, with no double counting. Junior trio reread already credited. All 31 findings retained (2 MAJOR, 29 MINOR); effective locator identities and JSON pointers mechanically revalidated, not final semantic consolidation. QA15-015 upstream terminology/downstream label, QA15-022 privacy boundary, QA15-030 corrected locator and QA15-031 Senior candidate extension preserved/rechecked. Script-basics L19 is already accepted nonblocking OBS-07.01 (PR #8 comment 7416346426; closure 7418108931), no duplicate. Global semantic claim/source, edge/anchor and final finding consolidation remain incomplete; zero new native credit. All record dispositions and previous counts/ledgers retained. Gate B HOLD, no acceptance candidate or later sprint authorized.

[Evidence supplement](qa-checkpoint-15e.json).

## PE-01 scope execution: full raw reading coverage

All 38 residual independent raw page reads completed (27 previously without full-content review and 11 previously indexed), bringing the strict reading dimension to 264/264 files, 88/88 trios, without duplicate credit. The 88 candidate entry dispositions remain 47 PASS/41 HOLD; 120 intents, 720 variants, 75 assessments and eight projects retain prior dispositions. All 31 findings remain open (2 MAJOR, 29 MINOR). QA15-015 also affects the derived localized CS01 archive reference label (PT/ES line 327); no new finding or native credit. The global source-locale claim, semantic prerequisite, anchor and final finding-scope dimensions are not yet certified. Gate B HOLD; no acceptance candidate or Sprint 15C. [Consolidated scope-execution evidence](qa-scope-execution.json).

## PE-01 · Cumulative T07–T10 candidate consolidation

The 264/264 independent full reads and 88/88 locale trios are reused by immutable identity, with no repeated read credit. Canonical/source reconciliation records 120 intents (83 PASS/37 HOLD), 720 variants (595/125), 75 assessments (71/4), nine mock rounds and eight project HOLDs; entry candidate dispositions remain 47 PASS/41 HOLD. The 87 entry and 11 module edges have progression rationales and exact localized prerequisite evidence. Historical source statuses remain 643 documentary, 51 unverified, 2 unavailable, 24 native-verified; zero new native credit.

Navigation extraction in 15 bounded batches: 264 pages, 2,862 local link occurrences, 792 language links, 261 localized prerequisite links, 264 guide links, 462 of 468 expected neighboring links; zero missing existing local targets or cross-locale destination errors. No local fragment hyperlinks occur in the examined pages. Record headings: 360 operation, 216 non-mock assessment, 27 mock-round headings; nine mock session parent-page associations, not GitHub heading anchors. QA15-032 records six missing forward links at two M09 group boundaries in three locales. QA15-033 records the three guide indexes' stale M05–M09 planned status and absent module entry points, despite 88 published manifest entries. v1.0.0 remains a release target.

All 31 original IDs preserved; QA15-032 (MINOR) and QA15-033 (MAJOR) added: 33 tracked IDs, 3 MAJOR, 30 MINOR, 0 BLOCKER. QA15-002 linked to historical OBS-08.01, not counted as a new independent defect; QA15-005 includes nine M04 trios, QA15-015 includes eight derived archive-title link occurrences in PT/ES across QS07, QS11, CS01 and TS02, and QA15-031 retains both Mid/Senior R1 scopes. CM02 PT wording is semantically consistent with A then B in context; no new finding. Seventy-five targeted direct locator pages and 167/167 inherited canonical pointer checks retained. No corrections performed; minimum scopes remain proposals for separate authorization.

**Disposition: candidate T07–T10 consolidation delivered; Gate B HOLD.** Cumulative individual candidate reasoning, full localized read evidence and exact source mappings are not independent fresh source-language claim certification. Open MAJOR findings QA15-008, QA15-013 and QA15-033 remain unresolved. No final AC acceptance, no curriculum/code/catalog/renderer changes, tests, CI invocation, PR, merge, repin, release, integration or subsequent sprint started.

- [Navigation ledger](qa-navigation-ledger.json)
- [Consolidated findings](qa-findings-consolidated.json)
- [Cumulative semantic reconciliation](qa-semantic-reconciliation.json)
- [Candidate consolidation receipt](qa-final-consolidation.json)
