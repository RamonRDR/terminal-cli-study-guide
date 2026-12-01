# Sprint 05 · Environment & Configuration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Sprint 04 closed, 24/24 accepted. FMA-01–12, CR-01–04 and CI-04.01–04 closed. Post-merge CI: 225 unit executions, 42 M02 groups, 193 fixed commands, 42 steps; zero errors. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).

Scope: seven existing M03 IDs, 21 localized lessons, 210 required sections; 30 published / 58 planned; all 69 prior lesson blobs unchanged. Standard and contract 0.2.0 unchanged. 05A specification, 05B lessons, 05C harness/tests, 05D real CI/Codex/independent audit, 05E explicit squash and post-merge closure.

Fixed coverage: seven groups per native shell, two top-level shell subprocesses per group (14 per shell, 84 total in 42 groups), plus one nested child in the scope case per shell (six nested children). Linux Bash; macOS Bash/Zsh; Windows CMD/PowerShell 5.1/PowerShell 7. Compare exact stdout, stderr and status. PATH precedence uses two controlled fixture executables and two orders; working directory contains no executable of the same name. Scope tests actual child inheritance and a fresh independent process. Profiles test clean-start marker absence and read fictional profile text, not real profile execution. Aliases/functions test shell-specific classification and function invocation; CMD tests internal command and fixture executable, not DOSKEY. History tests fictional text reading, not interactive history. Diagnostics compare two known marker values.

Isolation: explicit minimal child environment, only required Windows system path from host, temporary HOME/ZDOTDIR/USERPROFILE/APPDATA/TEMP, fixed PATH, no BASH_ENV/ENV, no inherited secrets or user profile reads. Shells resolved before restriction; no printing host environment or raw paths. No persistent configuration, elevation, downloaded scripts, network, arbitrary Markdown execution or concurrent-adversary guarantee. Check exact fixture names/types/bytes and single hard links before/after, no symlinks/junctions/reparse points. Fail closed on mismatch. Runtime-created home/cache files are outside the fixed fixture byte inventory but now subject to FMA-13 type/link checks and removed with lab. Clean flags do not eliminate all system startup code. Interactive behavior, WSL/Git Bash/emulators and generic compatibility remain untested. Counts are planned, pending actual CI.

Regression inventory: 11 new M03 unit methods and one new curriculum method; initial historical target 87 unit-method executions per runner (261 total). Windows transport method returns without native assertions on other OSes. Fixed stream oracle, explicit environment, PATH order, unexpected entry, same-content hard link, mutation, empty root and command/prefix rejection are covered. Aggregate method counts are distinct from native shell cases.

## Acceptance criteria

- [ ] AC-05.01 · Sprint 04 closure and exact baseline
- [ ] AC-05.02 · Governance unchanged
- [ ] AC-05.03 · Trilingual specification
- [ ] AC-05.04 · Seven canonical M03 lessons
- [ ] AC-05.05 · 21 localized documents
- [ ] AC-05.06 · 69 prior lesson blobs preserved
- [ ] AC-05.07 · Structural and semantic parity
- [ ] AC-05.08 · Canonical objectives, IDs and dependencies
- [ ] AC-05.09 · 264 paths unchanged
- [ ] AC-05.10 · Standard inventory unchanged
- [ ] AC-05.11 · Contract 0.2.0 unchanged
- [ ] AC-05.12 · 30 published / 58 planned
- [ ] AC-05.13 · Environment variables
- [ ] AC-05.14 · PATH and executable resolution
- [ ] AC-05.15 · Variable scope and inheritance
- [ ] AC-05.16 · Profiles and startup
- [ ] AC-05.17 · Aliases and functions
- [ ] AC-05.18 · History and privacy
- [ ] AC-05.19 · Environment diagnostics
- [ ] AC-05.20 · Isolation, safety and regressions
- [ ] AC-05.21 · Real three-runner CI and prior regressions
- [ ] AC-05.22 · Codex exact HEAD and independent audit
- [ ] AC-05.23 · Explicit authorized squash
- [ ] AC-05.24 · Post-merge validation and closure

## RC05-01 / CR-05

RC05-01 / CR-05: initial workflow 46690862975 timed out in the first Windows PowerShell 5.1 case after 20 seconds. Cause remains a hypothesis pending native evidence. Explicit runtime module path from the resolved executable (verify bundled Management and Utility manifests), reset PSModulePath before commands and nested child, append only System32 after the two fixture PATH entries for PowerShell, keep analysis cache in disposable lab, disable PowerShell telemetry/update check. No inherited host PATH, PSModulePath, profile/history or secret values. Two fixed startup probes per PowerShell version (engine major and environment provider; four additional top-level subprocesses on Windows), separate from 84 curricular commands/6 nested children. Timeout bounded at 40 seconds for PowerShell and 20 elsewhere, not the sole correction; sanitized START/VERIFIED elapsed and failure classification, no raw argv/stdout/stderr on error. CR-05: preserve 12 correct lesson blobs; byte-level regression checks exact fixed commands and one slash in each format, native fixed Bash probes 7 positive/1 negative on Ubuntu and macOS Bash only (16 subprocesses total, distinct from curricular and startup probes). No Markdown executed. Five additional unit methods, prior RC05-01 target 92 methods per runner / 276 total (subsequently passed), not all methods native on every OS. Gates pending.

[Microsoft PSModulePath](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_psmodulepath?view=powershell-5.1) · [Microsoft environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-7.6) · [HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7318080042).

### FMA-13–15 correction candidate

FMA-13: check all seven runtime directories and their descendants by lstat/type/link metadata, before and after every fixed invocation, including failure and the final subprocess. Allow ordinary runtime-generated directories and single-link regular files with variable contents; no byte inventory for runtime data. The explicitly writable ModuleAnalysisCache and history leaves may be absent or regular single-link files, not directories, symlinks, junctions, reparse points or hard-link aliases. No following links or reading external runtime content. Preserve the exception for trusted system module manifests and all prior fixed fixture checks. No concurrent-adversary or OS sandbox guarantee. Test ordinary/absent cache, wrong type, hard link, POSIX live/dangling symlink, synthetic junction/reparse, native Windows junction, pre-launch rejection and first/final-step substitution on success/failure with fictional external sentinel.

FMA-14/15: six lesson families revised in EN/PT-BR/ES (18 documents), keeping ten sections each, original titles/IDs/objectives/navigation, and correct printf spans. Explicit disposable training session/account precondition, temporary POSIX home/history, named marker reset without reading prior value, verified absence, nested versus independent child, startup flags only illustrative without safe preparation, full manual PATH lab with exact fictional fixtures, permission/extension, empty work directory, two explicit PATH orders, selected-path equality before execution and full-path contrast. No compulsory Python/Git for learners. Windows interactive practice requires disposable training account; otherwise safe fictional text activity. Aliases and diagnostics reference verified lab. Do not claim personal-account isolation or interactive history certification.

Eight additional unit methods (24 M03 methods, 100 total methods per runner / 300 executions planned). The 84 curricular commands/42 groups/6 scope children, four startup probes, 16 documentary Bash subprocesses and 12 positive/12 negative CR-05 byte subcases per runner remain. New FMA-14 native controls: one seeded inherited contrast and one reset control per environment (12 top-level subprocesses, 12 explicit nested children). New FMA-15 native lookup: two orders per environment (12 top-level subprocesses); compare actual candidate path(s) with the lab, not print raw paths. Additional documentary structural controls: 12 positive and 12 negative document mutations per runner. Counts of synthetic/metadata subcases are derived from method source and distinct from native subprocesses. Native Windows junction uses OS junction creation in disposable lab; POSIX symlink tests are native there and junction/reparse metadata simulations run cross-platform. Gates and independent re-audit pending. Historical 87/261 and 92/276 are prior candidate targets, not current target. CI-05.01 and CR-05 remain closed; new FMA-13–15 await evidence. [Audit HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7320048313) · [Prior Quality Gates PASS](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7319820260).

### RC05-02 / CI-05.02 correction candidate

Workflow 46711628489 attempt 1: Ubuntu 100/100 methods passed, Windows 99/100 (one error in test_native_inherited_marker_reset), macOS cancelled with null steps and unavailable log (404 BlobNotFound). The fixed workflow already has fail-fast disabled; cancellation cause unproven. Prior failure reached the strict record oracle in the first Windows shell (CMD), but did not log case index, exit status or individual stream comparisons. No proven timeout, quoting or whitespace root cause.

Keep the strict exact LF/CRLF oracle and zero status/empty stderr requirements, all prior isolation and fixtures. Correct fixed CMD marker transport: raw command line, explicit /d /v:off /s /c at both boundaries, grouped IF branches, no whitespace adjacent to command separators, verify exact M03_SHARED=child record inside nested CMD and local marker presence/absence. No blanket environment inheritance or raw paths/streams. Add shell/mode/index START, exit status, exact stdout-match, empty-stderr and trailing-space-only diagnostic booleans; whitespace comparison is diagnostic only and never an acceptance normalization. Retain two exact previous CMD commands and prior transport as Windows-only observational probes to distinguish the original cases; report their outcomes without using them to accept the replacement. Each replacement case must pass the original strict oracle. Native CMD reproduction pending new CI. No lesson or workflow changes in this correction.

Three additional unit methods (27 M03 methods, 103 methods per runner / 309 total planned): fixed CMD transport positive/negative assertions, strict diagnostic/oracle assertions with redaction, two native CMD legacy diagnostic invocations (two possible nested children; count actual results separately, not accepted curriculum). Six negative stream variants per five labels and one redaction case per runner; positive strict checks per label. Prior 100/300 was a target; only 200 methods ran on the failed workflow. Preserve 42 groups/84 curricular commands/6 children, four PowerShell startup probes, 16 documentary Bash subprocesses, 72 CR-05 byte subcases, 12 FMA-14 acceptance invocations/12 explicit children, 12 FMA-15 lookup invocations and 72 structural subcases. All prior regression targets unchanged. FMA-13–15 and CI-05.02 open pending new exact-HEAD gates and separate re-audit; CR-06 resolved with evidence 4758993254. [Quality Gates HOLD](https://github.com/RamonRDR/terminal-cli-study-guide/pull/6#issuecomment-7321123662).
