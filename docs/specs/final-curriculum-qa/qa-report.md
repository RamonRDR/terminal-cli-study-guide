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
