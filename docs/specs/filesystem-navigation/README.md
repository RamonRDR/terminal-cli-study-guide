# Sprint 03 · Filesystem & Navigation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Baseline: Sprint 02 closed, 24/24 accepted. Exact main and tree below. Scope: eight existing M01 IDs, 24 new trilingual files, 16 published / 72 planned entries, no contract/schema or Standard inventory change; all 24 M00 blobs remain identical. Preserve module-local navigation; first M01 prerequisite links to M00 safe workspace and guide indexes both modules. No release or integration.

Main: `0c65587cac83dfffc755c9b7772760420d4a097e` · Tree: `31f7140fb766b595685694fcaa4405ad3cadffb7` · [Sprint 02 closure](https://github.com/RamonRDR/terminal-cli-study-guide/pull/3#issuecomment-7289258737) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/46490832072).

03A specification and baseline; 03B educational content; 03C validation and regression; 03D PR, actual three-runner logs, Codex exact HEAD and independent audit; 03E explicit squash, post-merge validation and closure. Criteria remain unchecked until evidence and acceptance.

Fixed M01 smoke cases: paths, navigation, listing, creation, copy/move, deletion, discovery, metadata, one case per required shell (Linux Bash; Windows CMD, Windows PowerShell 5.1, PowerShell 7; macOS Bash/Zsh). Each case uses a fresh temporary workspace and fixed literal fixture names; check regular files/directories and no links/junctions before commands; no arbitrary Markdown execution, wildcard deletion, elevation or external paths. Verify actual effects including original, renamed copy, deletion sentinel, search membership and metadata; POSIX-only optional symlink inspection test creates a relative link inside its temporary fixture. Windows dot-name listing is not a Hidden attribute test. Interactive deletion examples are not executed as interactive tests; fixed exact-file deletion is confined to generated fixtures. Record actual OS, executable, version/build, command, return code and verified results. Compatibility for other examples, Git Bash, WSL, emulators, Windows symlink creation and full GNU/BSD option parity remains unverified.

## Acceptance criteria

- [ ] AC-03.01 · Official Sprint 02 closure and exact baseline
- [ ] AC-03.02 · Governance unchanged
- [ ] AC-03.03 · Trilingual specification
- [ ] AC-03.04 · Exactly eight canonical M01 lessons
- [ ] AC-03.05 · 24 new localized documents
- [ ] AC-03.06 · 24 M00 lesson blobs preserved
- [ ] AC-03.07 · Structural and semantic parity
- [ ] AC-03.08 · Canonical objectives, IDs and dependencies preserved
- [ ] AC-03.09 · 264 canonical paths preserved
- [ ] AC-03.10 · Standard inventory unchanged
- [ ] AC-03.11 · Contract 0.2.0 unchanged
- [ ] AC-03.12 · 16 published and 72 planned entries
- [ ] AC-03.13 · Relative and absolute paths
- [ ] AC-03.14 · Directory navigation
- [ ] AC-03.15 · Listing and hidden entries
- [ ] AC-03.16 · Disposable file and directory creation
- [ ] AC-03.17 · Copy, move and rename with verification
- [ ] AC-03.18 · Exact-target safe deletion
- [ ] AC-03.19 · File discovery and globbing differences
- [ ] AC-03.20 · Metadata and links
- [ ] AC-03.21 · Preserve regressions and actual CI on three systems
- [ ] AC-03.22 · Codex exact HEAD and independent audit
- [ ] AC-03.23 · Explicitly authorized squash only
- [ ] AC-03.24 · Post-merge validation and official closure
