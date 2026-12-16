# Sprint 15 · Final Curriculum QA

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main `5efb1615bc86330c8740594371e025d20c4ded6d` · Tree `2fe58829b13568bf1771e3ca72e6ddbe78633203` · Parent `d1f8243e1acb9c6f2630a34e87d372445599c660` · Ruleset 28407104 · PR #15 MERGED · [Closure 7658837715](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658837715) · [AC-14.23 7658542331](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658542331) · [FMA R4 7658487704](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7658487704) · [RC14-07 7657727106](https://github.com/RamonRDR/terminal-cli-study-guide/pull/15#issuecomment-7657727106) · [push/main 49017621626](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/49017621626) attempt 1 SUCCESS.

## 1. Scope and normative sources

15A is a planning candidate only. EN primary, PT-BR and ES semantic parity, independent MIT guide, Standard profile. 15/19 closed (78.95%); Sprint 15 not accepted. No curricular changes, tests, PR, release or integration in 15A. Normative sources reviewed by title/version; private Drive URLs excluded.

Architecture & Integration v1.17; Learning Hub Assessment Standard v1.0; Curriculum & Learning Paths v1.1; Master Checklist v1.3 (01, 02, 05; AC-FIN-01/02/05); constitution CONST-01–12; ADR 0001–0009; Sprint 14 integration contract and handoff.

[Constitution](../project-foundation/constitution.md) · [ADRs](../../adr/README.md) · [Roadmap](../../roadmap.md) · [Contract](../learning-hub-foundation/integration-contract.md) · [Handoff](../learning-hub-foundation/handoff.md).

## 2. Inventory and inherited evidence

Planning inventory observed from manifest/tree and catalog reads: 88 unique IDs, 264 distinct exact paths, all published; 87 earlier entry edges, 11 module edges; 120 intents/720 variants, 75 assessments and eight projects. One EN entry per module and the first lesson PT-BR/ES headings inspected to design the review; this is not a 264-file semantic audit. Distributions Junior/Mid-level/Senior: quiz 12/12/12, challenge 4/4/4, question 8/8/8, project 3/3/2, mock 1/1/1 (30/45/60).

| ID | Module | IDs | Paths | Prerequisites |
| --- | --- | ---: | ---: | --- |
| M00 | Getting Started & Fundamentals | 8 | 24 | — |
| M01 | Filesystem & Navigation | 8 | 24 | M00 |
| M02 | Pipelines, Redirection & Text Processing | 7 | 21 | M01 |
| M03 | Environment & Configuration | 7 | 21 | M00 |
| M04 | Processes, Permissions & Troubleshooting | 9 | 27 | M01, M03 |
| M05 | Shell Scripting & Automation | 10 | 30 | M02, M03, M04 |
| M06 | Developer Tools & Professional CLI | 9 | 27 | M05 |
| M07 | Practical Projects | 8 | 24 | M01 |
| M08 | Command Reference | 14 | 42 | — |
| M09 | Practice & Technical Interviews | 8 | 24 | M00 |
| Total | | 88 | 264 | 11 |

Historical evidence reused, not rerun: 840/840 (223 historical + 57 Sprint14 per runner, 669 + 171 aggregate), 63/63; Ubuntu 150771381315, macOS 150771381034, Windows 150771381374. 264/264 curricular SHA/mode, 11 pinned blobs, 5 catalog/schema pairs, 36 historical scripts/tests. Reference pin 432/128/6083711; 390 schema-only, 27 contextual, 51 prior, 27 title, 36 nested and 45 entity negatives; 48 nested extractions, 36 entity target entries/9 anchors, 12 literal/3 ordinary headings, 3 entity positives, 12 diagnostics/24 invalid syntax/3 help, exact projections, independent reader, synthetic A-B-A. M08 12/52; M09 18/48/18/6/6; 800 PS, 38 Desktop, 4 processes/8 expressions. Seven Sprint14 threads resolved.

## 3. Traceability matrix

Generate a read-only traceability ledger from the exact manifest, not a second canonical catalog. 88 entry rows keyed by moduleId/entryId, with kind/order/prerequisites/objective and EN/PT-BR/ES exact path+blob+mode, section/line or stable anchor, semantic parity, terminology, code/example intent and safety, navigation targets, evidence IDs, status, finding ID, reviewer/date and limitations. Each of 264 files receives a read/semantic disposition; distinguish inherited mechanical PASS from human semantic PASS. Expand linked record rows for all 120 intents (720 variants with independent status/evidence), 75 assessments and eight projects; record sourceIds, entryId/parentEntryId, round IDs, rubric/answer, projection owner and locale occurrence. Deduplicate canonical IDs, not locale obligations. Example row m00.terminal-concepts: paths derive from manifest, 3 locale section sets (Objective/Objetivo, Prerequisites/Pré-requisitos/Prerrequisitos, Concepts/Conceitos/Conceptos, Examples, Expected results, Common errors, Safety, Guided activity, Summary, Navigation); observed headings are structural evidence only, semantic status PENDING. For M07 use project structure; M08 category operations and variant records; M09 assessment-specific structure rather than imposing lesson headings. Ledger status PENDING/PASS/HOLD/N/A with justification (N/A only for nonapplicable dimensions, never to hide an unread page); record artifact path/blob and evidence locator for each decision.

## 4. Risk-based review

Prioritize R1 safety and technical correctness (destructive operations, paths/links, quoting, encoding, process ownership, permissions, credentials); R2 semantic parity and pedagogy (misleading equivalences, prerequisites, outputs, explanations, rubrics, difficulty versus seniority); R3 evidence drift (generated projections, reference/assessment source mapping, actual shell/version claims); R4 navigation/terminology/editorial consistency. Review all rows; prioritization changes sequence, not coverage. Use canonical source plus independent platform documentation when a material technical claim is uncertain; external links are not availability-certified. Compare code intent, argument/quoting/exit semantics, expected outputs and failure paths; never execute arbitrary examples or require administrator privileges. Six native environments are Ubuntu Bash, macOS Bash/Zsh, Windows CMD/Windows PowerShell 5.1/PowerShell 7. Windows Terminal is emulator; Git Bash/WSL not tested by these runner labels. Preserve CI-06.03 and two PS5.1 illustrative slots, CMD ver/file metadata alternatives, documentary scheduling, optional tools, OBS-07.01/08.01/12.01/13.01, local_only/manual/documentary/unverified and no native-credit promotion; single-writer, atime/cache exclusions, synthetic rollback, cooperative deadline and bounded reference grammar. No exhaustive compatibility or sanitizer guarantee. Historical PASS is not blanket semantic proof.

## 5. Tasks and phase gates

T01–T06 / 15A: verify baseline, norms, inventory, risk plan, matrix design and AC; six documentation files only in dedicated branch, English commit, no PR. T07–T10 / 15B: separately authorized read-only semantic review all 264 files and all linked records; produce localized QA evidence ledger/report on branch only if authorized; no fixes. Gate B requires coverage counts and all findings with IDs, severity, source paths/lines, expected vs observed, evidence, affected locales/records and suggested minimum scope; unknown material claims HOLD. T11–T14 / 15C: separately approve consolidated findings and exact allowed files before changing any curricular content; if none, evidence-only candidate. Default preserve all baseline curricular paths/blobs, catalog/schema/lock/historical scripts; any necessary exception must list old/new SHA/mode, reason, locale parity, canonical-source/projection dependencies, independent oracle and focused positive/negative regression, with explicit maintainer approval. Never edit historical pin or move tags; a changed canonical release pin is later separately approved. New tests only for material uncovered risks; no arbitrary quota. Draft PR with audit ledger, diff and evidence; existing validators/check modes read-only, regenerated projections only from approved source change; no direct manual edits to generated projections. T15–T18 / 15D: exact HEAD three-runner actual logs and Codex, resolve threads after proof, independent FMA; HOLD on failures/drift/unresolved findings, no automatic retry. T19–T21 / 15E: separately authorized Ready if necessary (check any triggered Codex), guarded squash, verify signed main/tree/sole parent, rules and branch deletion; real push/main CI, closure 24/24. Scope gate: preserve Sprint16–18, registry, other guides, website, production, administration, budget, releases/tags. No paid service or AI/runtime. Reuse unchanged evidence by SHA and exact CI identities; do not relitigate historical findings without new evidence. No new native credit. Distinguish historical results, planned checks, actual executed checks and human judgment; no N/A for required gates.

## 6. Oracles and findings

Oracles: manifest/tree and canonical catalog/schema for structural counts, existing trusted validators/renderers for deterministic projections and exact source ownership, existing evidence map and source-pinned method assertions with real logs for native/subcase claims, platform docs and independent reviewer for semantic claims. Positive controls require real valid targets/outputs and negative controls reject for exact reason, not just nonzero. Findings QA15-NNN: BLOCKER (unsafe/incorrect or broken required gate), MAJOR (material semantic or parity gap), MINOR (nonmaterial editorial), OBS (accepted limitation only with rationale); BLOCKER/MAJOR HOLD until proven correction, MINOR requires disposition, no implicit waiver. Preserve prior closed seven threads. 15B deliverable is candidate report, not final AC PASS; 15D independent review verifies coverage and evidence before approval.

## 7. Acceptance criteria

All 24 criteria await phase-specific evidence; 15A does not mark them accepted.

| AC | Required evidence | State |
| --- | --- | --- |
| AC-15.01 | Signed baseline, closure and protected governance verified; no drift. | PENDING |
| AC-15.02 | Current norms, specification parity and authorized scope; source/version conflict ledger. | PENDING |
| AC-15.03 | 10 modules, 88 unique published IDs, 264 exact localized paths, no missing/extra or planned entries; baseline SHA/mode ledger. | PENDING |
| AC-15.04 | Complete matrix: 88 entry rows × 3 locales; each path/section has a locator and status; no unchecked row. | PENDING |
| AC-15.05 | 58 lessons: all 174 localized files, required ten sections in order and meaningful objectives/expected results. | PENDING |
| AC-15.06 | 8 projects: all 24 files; requirements, safe fixtures, deliverables, failure checks, rubric and cleanup aligned. | PENDING |
| AC-15.07 | 11 module and 87 entry prerequisite edges valid and earlier; progression and self-contained prerequisites semantically reviewed. | PENDING |
| AC-15.08 | EN/PT-BR/ES meaning, terminology, code tokens, caveats and instructional intent aligned; no forced literal translation. | PENDING |
| AC-15.09 | Previous/index/next, language links and cross-references match intended IDs/locale, correct endpoints and local target/anchor. | PENDING |
| AC-15.10 | Examples teach actual intent, syntax, output and exit status; check all examples semantically, map proven representative cases, no arbitrary execution. | PENDING |
| AC-15.11 | Safety/least privilege: fictional data, own disposable workspace/process, quoting, paths, cleanup, destructive-operation cautions. | PENDING |
| AC-15.12 | Compatibility matrix: each material claim mapped to exact shell/OS/version/status/evidence; illustrative/unverified never promoted. | PENDING |
| AC-15.13 | 120 command intents, 14 categories, 720 variants, 42 pages; review effects, caveats, sources and evidence statuses; exact projections. | PENDING |
| AC-15.14 | 36 quizzes: 12/12/12, 24 choice/6 boolean/6 text, correct typed answers, explanations, distractors and source alignment. | PENDING |
| AC-15.15 | 12 challenges 4/4/4 and 8 projects 3/3/2; objectives, manual rubrics, critical veto, difficulty separate from seniority; no runtime claims. | PENDING |
| AC-15.16 | 24 technical questions 8/8/8: self-contained prompts, model answers, errors, follow-up and C/J/V/S 0–8 anchored to objectives. | PENDING |
| AC-15.17 | 3 mocks 1/1/1, 30/45/60 minutes, three rounds each, coherent timing, C/J/V/S 0–24 and critical veto; manual/documentary. | PENDING |
| AC-15.18 | 75 canonical records and 8 projects, all source IDs/ownership/locale/versions and 24 assessment pages reconciled; five schemas and projections. | PENDING |
| AC-15.19 | Reference lock and trusted consumer boundary preserved; no repin/activation, no new execution/native credit; pin and A-B-A evidence maintained. | PENDING |
| AC-15.20 | Complete findings ledger, OBS and limitations; blocking findings resolved and retested or HOLD; no silent scope exception. | PENDING |
| AC-15.21 | Exact candidate PR CI all three runners; preserve 840 baseline methods/63 stages; additions only justified, actual logs and native evidence. | PENDING |
| AC-15.22 | Exact-HEAD Codex, all threads adjudicated, independent final audit of matrix, authorized diff, oracles and limitations. | PENDING |
| AC-15.23 | Separately authorized protected squash, signed main, exact tree, sole baseline parent, branch deletion and unchanged ruleset. | PENDING |
| AC-15.24 | Actual push/main logs, complete evidence and trilingual closure 24/24; no release or external activation. | PENDING |
