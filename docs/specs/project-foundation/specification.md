# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target v1.0.0, public MIT, guide ID `terminal-cli-study-guide`. Learners can configure a terminal, navigate files, process text, manage environments and diagnose errors, write safe scripts and reproduce a local application run. Windows CMD, Windows PowerShell 5.1, PowerShell 7, Bash, Zsh, Git Bash, WSL, Windows Terminal and VS Code terminal are in scope. Explain OS, shell, CLI, console and emulator separately; compare syntax, parameters, effects, aliases, outputs (objects vs text), quoting, paths, encoding and exit codes; GNU vs BSD where relevant. Never equate aliases or claim untested compatibility. Examples use disposable data and no real credentials or mandatory elevation. No browser simulator, server shell, AI grading or interviewer, paid service, compulsory Python/Git or modifications to existing guides.

Architecture: localized Markdown is the learning source; structured manifest (Sprint 01D) will describe IDs, order, objectives and prerequisites. Canonical JSON command catalog (120 logical operations in 14 categories), assessment banks, schemas and validators evolve in their own sprints. Trusted independent consumer, exact versions and external lock in Sprint 14; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate, activate only approved pins; retain previous pin and test rollback. Local practice only; mark unverified compatibility, and distinguish evidence by shell/version/OS.

Standard: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2), 3 mocks (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. 75 assessment records plus 8 projects; locales and shell variants do not multiply counts. Difficulty and recommended seniority are distinct.

## Planned curriculum

- M00 Getting Started & Fundamentals: 8
- M01 Filesystem & Navigation: 8
- M02 Pipelines, Redirection & Text Processing: 7
- M03 Environment & Configuration: 7
- M04 Processes, Permissions & Troubleshooting: 9
- M05 Shell Scripting & Automation: 10
- M06 Developer Tools & Professional CLI: 9
- M07 Practical Projects: 8
- M08 Command Reference: 14
- M09 Practice & Technical Interviews: 8

Total: 88 planned entries, not completed.

## Practical projects

- Junior: Workspace Builder
- Junior: File Inventory Reporter
- Junior: Environment Inspector
- Mid-level: Log Analyzer
- Mid-level: Backup & Restore Utility
- Mid-level: Local Application Runner
- Senior: Cross-platform Health Check
- Senior: Resilient Automation Pipeline

Local Application Runner must include a Python-independent alternative and evidence for the Junior Python Backend path. All projects require fictional data, instructions, validation and a rubric.

## Sprint 01D candidate

Historical snapshot (as of that stage; superseded by the Sprint 01 closure below).

The planned manifest, schema and validation are implemented in the candidate; no learning content is published. Contracts are preliminary and require the PR gates before acceptance. [Contracts](contracts/README.md).

## Sprint 01 closure / Sprint 02

Sprint 01 and 01D closed, 24/24 accepted. Three runners passed, 22 tests and 16 fixtures each, six fixed shell smokes, zero errors. FMA-01–04 and CR-01 closed. These are historical results. 2026-11-30 · main `12d3ab109893aed1bf93577f2d13339ed177f27a` · [Official closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/2#issuecomment-7285826225) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46470039347).

Contract 0.2.0 (Sprint 02 candidate): guide status planned for zero published entries, in-progress for partial publication, published for all entries; entry status planned or published. Published requires exact tracked regular nonempty UTF-8 files for three locales; lessons require ordered localized headings, matching objectives and navigation. Planned paths must remain absent, including case-insensitive collisions. Published prerequisites must be published. Stable IDs, paths, dependencies and Standard inventory preserved. Published describes repository availability, not a release. Only M00 is materialized here. Semantic parity and example correctness require review.
