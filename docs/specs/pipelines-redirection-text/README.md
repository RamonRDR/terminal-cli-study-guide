# Sprint 04 · Pipelines, Redirection & Text Processing

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Main: `63eb3e889862c903fd938e2cb096cfd53dfc74ea` · Tree: `239cc2441e2b32e63403573f3cad4f72c5b41319` · [Sprint 03 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/4#issuecomment-7296747370) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46547968414).

Scope: seven existing M02 IDs, 21 new localized lessons, 23 published / 65 planned; all 48 M00/M01 blobs unchanged. 04A specification; 04B lessons; 04C fixed harness and regressions; 04D PR, actual logs, exact HEAD Codex and independent audit; 04E explicit squash and post-merge closure. Seven fixed case groups per shell: Linux Bash; macOS Bash/Zsh; CMD, Windows PowerShell 5.1 and PowerShell 7. Each uses a fresh temporary fixture and exact regular-file state before/after every command. Validate stdout, stderr and status independently, ordered records with duplicates, exact redirection bytes including version-specific BOM, and encoding/line endings. Console records allow uniform LF or CRLF on Windows, LF only on POSIX; raw file bytes are never normalized. Native no-match status 1 is distinct from command failure; empty PowerShell objects may be successful. CMD fc /b checks equality and difference using exit status; localized display redirected to NUL. PowerShell output-file redirection is tested; cmdlet error-stream formatting remains instructional. POSIX od verifies hex bytes, PowerShell BitConverter verifies file bytes and explicit UTF-8 decoding. Fixed shell examples are not arbitrary Markdown execution. No elevation, interactive pager testing, hostile concurrency guarantee, Git Bash/WSL/emulator certification, release or integration. Criteria remain unchecked until evidence and acceptance.

RC04-01/CR-03: CMD receives a raw Windows command-line string with an explicit executable and /d /s /c wrapper; interior quotes are unchanged and only exact fixed Step values are allowed. Native Windows regressions execute nine quoted FINDSTR, FIND and FOR /F commands, including positive and no-match cases, and verify the independent fixture state. Other shells retain argument sequences. RC04-02: hexadecimal evidence is one data row with exactly the expected bytes. GNU accepts one LF terminator; Darwin permits one additional empty final line from BSD od (as observed in job 142312854313). Reject extra data rows, a third LF, CR, malformed tokens, wrong bytes and whitespace-filled extra lines; do not normalize file bytes. Native compatibility is pending actual CI.

FMA-10–12 correction candidate: M02 now uses its own flat-fixture state validator, preserving M01. Require regular files, no reparse points/junctions/symlinks, exactly one hard link (missing/zero count fails closed), and exact expected names/bytes before and after each completed subprocess. Actual same-volume hard links are required for the native regression; no elevation or fallback claiming native success. Each native shell runs three regression scenarios (four real writes without substitution, first write followed by postflight alias rejection, first write followed by next-preflight alias rejection); outside sentinel checked at each boundary. A separate actual source-alias regression runs per OS. No hostile concurrency guarantee. Original 133 commands unchanged; 10 extra commands per shell (one pipeline, eight filter, one count), 193 total in 42 groups. contrast.txt has 13 ordered records including partial matches, case variants, literal metacharacters and duplicates. Five real semantic cross-oracle rejections per shell (30 total), plus independent predicate oracle in unit tests. CMD FIND /C counts matching lines, not occurrences; nine original native quote regressions retained, 29 simulated CMD constructions per runner. Header-bearing fields.txt projection aligned in all three lessons. Expected 75 unit methods per runner (225 total), 18 native redirection scenarios (6 positive/12 negative), 36 real redirection subprocesses in unit regressions, three source-alias controls, 25 synthetic semantic mutation rejections per runner. Evidence pending new CI and independent re-audit.

## Acceptance criteria

- [x] AC-04.01 · Official Sprint 03 closure and exact baseline
- [x] AC-04.02 · Governance unchanged
- [x] AC-04.03 · Trilingual specification
- [x] AC-04.04 · Seven canonical M02 lessons
- [x] AC-04.05 · 21 localized documents
- [x] AC-04.06 · 48 M00/M01 blobs preserved
- [x] AC-04.07 · Structural and semantic parity
- [x] AC-04.08 · Canonical objectives, IDs and dependencies
- [x] AC-04.09 · 264 paths unchanged
- [x] AC-04.10 · Standard inventory unchanged
- [x] AC-04.11 · Contract 0.2.0 unchanged
- [x] AC-04.12 · 23 published / 65 planned
- [x] AC-04.13 · Input/output streams
- [x] AC-04.14 · Safe redirection and exact file effects
- [x] AC-04.15 · Text and object pipelines
- [x] AC-04.16 · Full and partial reading
- [x] AC-04.17 · Filtering and matching
- [x] AC-04.18 · Sorting, counting and transformation
- [x] AC-04.19 · Encoding, BOM and line endings
- [x] AC-04.20 · Safe fixtures and independent validation
- [x] AC-04.21 · Prior regressions and real three-runner CI
- [x] AC-04.22 · Codex exact HEAD and independent audit
- [x] AC-04.23 · Explicit authorized squash
- [x] AC-04.24 · Post-merge validation and closure

## Official closure

Sprint 04 closed, 24/24 accepted. FMA-01–12, CR-01–04 and CI-04.01–04 closed. Post-merge CI: 225 unit executions, 42 M02 groups, 193 fixed commands, 42 steps; zero errors. Main `4d8076afcf59dc7bed1d190fffb236c48a68ab53` · Tree `9cfd094a6f1dfa101e5ed112e67f5c2725206e03` · [Closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/5#issuecomment-7317290662) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46688455933).
