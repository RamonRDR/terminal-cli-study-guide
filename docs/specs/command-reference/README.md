# M08 · Command Reference: Sprint 10 specification

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope approved for planning only; publication and execution require separate authorization.

## Scope and immutable baseline

Sprint 09 CLOSED on 2026-12-07, AC-09.01–24 PASS (24/24). PR #10 signed squash, single parent, identical approved tree, automatic branch deletion, protected main and Ruleset 28407104 unchanged. Actual post-merge CI attempt 1 SUCCESS: 498/498 unit executions (166 per runner), 57/57 steps, 40/40 native M07 slots, 170 calls, six shell probes, 40 evidence records; eight documentary combinations no native credit; three separate Python groups/nine calls/three probes. M00–M06 retained, M04 106/106 of 108 planned with two PS5.1 illustrative, M05 30/30 scheduling documentary, M06 24/24. 174 prior lessons plus 24 M07 localized project files/240 sections = 198, 66 published/22 planned, 88 IDs/264 paths, Standard 0.2.0. 27 historical findings remain CLOSED; CR-09.01/CI-09.01/CI-09.02 CLOSED; CMD internal cause not isolated; OBS-07.01/OBS-08.01 OPEN nonblocking. All prior limitations retained; no separate Codex security review. 10/19 milestones accepted (including discovery).

Main `2d37762c6d74112c6d29246b352d16b4594b3d04` · tree `116a627e0b98f6916edb2d531f19fabedfc39d4a` · parent `7c8f0b5e713932ace9cdc2175f2b127e13c668fc` · manifest `43007c990ad37af17a2b1d4e61c2c7b7c2bc130a` · [Closure / Encerramento / Cierre](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485729636) · [CI](https://github.com/RamonRDR/terminal-cli-study-guide/actions/runs/47843765700) · [Audit](https://github.com/RamonRDR/terminal-cli-study-guide/pull/10#issuecomment-7485008582).

10A planning only: 14 existing M08 categories/120 proposed intent IDs, 42 future localized files, independent canonical catalog/schema, 720 planned compatibility classifications, 12 proposed archive/hash native gap slots (2/4/6). 80 published/8 planned and 240 localized curricular files are targets after 10B only; no M08 materialization, code or CI in 10A. 24 acceptance criteria pending. 10B–10E separately authorized.

## Canonical inventory of proposed stable operation IDs

The manifest fixes the 14 categories and counts; the intent IDs below are proposed for approval in 10A, not published records or commands. One logical intent counts once regardless of variants or locales. Stable ID = m08.<category>.<operation>. Existing navigation IDs remain unchanged.

### Help and command discovery (8)

`m08.command-discovery` · M00 help-discovery; M06 S1

1. `m08.command-discovery.locate-command` · Locate command
2. `m08.command-discovery.identify-command-kind` · Identify command kind
3. `m08.command-discovery.list-command-candidates` · List command candidates
4. `m08.command-discovery.view-usage` · View usage
5. `m08.command-discovery.read-help` · Read detailed help
6. `m08.command-discovery.find-help-topic` · Find help topic
7. `m08.command-discovery.inspect-command-version` · Inspect command version
8. `m08.command-discovery.resolve-alias` · Resolve alias

### Filesystem and navigation (12)

`m08.filesystem-navigation` · M01 paths/navigation/listing; M06 S2; M07 P01/P07

1. `m08.filesystem-navigation.current-directory` · Current directory
2. `m08.filesystem-navigation.change-directory` · Change directory
3. `m08.filesystem-navigation.parent-directory` · Go to parent directory
4. `m08.filesystem-navigation.home-directory` · Go to home directory
5. `m08.filesystem-navigation.list-directory` · List directory
6. `m08.filesystem-navigation.list-hidden` · List hidden entries
7. `m08.filesystem-navigation.list-recursive` · List recursively
8. `m08.filesystem-navigation.list-details` · List details
9. `m08.filesystem-navigation.absolute-path` · Resolve absolute path
10. `m08.filesystem-navigation.join-path` · Join path components
11. `m08.filesystem-navigation.path-exists` · Check path existence
12. `m08.filesystem-navigation.directory-stack` · Use directory stack

### File management (10)

`m08.file-management` · M01 create-files/copy-move/delete-safely; M07 P01/P05

1. `m08.file-management.create-directory` · Create directory
2. `m08.file-management.create-file` · Create file
3. `m08.file-management.write-file` · Write file
4. `m08.file-management.append-file` · Append file content
5. `m08.file-management.copy-file` · Copy file
6. `m08.file-management.copy-directory` · Copy directory
7. `m08.file-management.move-file` · Move file
8. `m08.file-management.rename-entry` · Rename entry
9. `m08.file-management.remove-file` · Remove file safely
10. `m08.file-management.remove-empty-directory` · Remove empty directory

### File search and metadata (8)

`m08.file-search` · M01 search-files/metadata-links; M07 P02

1. `m08.file-search.find-by-name` · Find by name
2. `m08.file-search.find-by-extension` · Find by extension
3. `m08.file-search.find-by-type` · Find by type
4. `m08.file-search.find-by-size` · Find by size
5. `m08.file-search.find-by-modification` · Find by modification time
6. `m08.file-search.inspect-file-size` · Inspect file size
7. `m08.file-search.inspect-timestamps` · Inspect timestamps
8. `m08.file-search.inspect-link-target` · Inspect link target

### Text processing (10)

`m08.text-processing` · M02 read-text/filter-text/transform-text/encoding; M07 P04

1. `m08.text-processing.read-text` · Read text
2. `m08.text-processing.first-lines` · Read first lines
3. `m08.text-processing.last-lines` · Read last lines
4. `m08.text-processing.match-literal` · Match literal text
5. `m08.text-processing.match-pattern` · Match pattern
6. `m08.text-processing.count-lines` · Count lines
7. `m08.text-processing.sort-lines` · Sort lines
8. `m08.text-processing.unique-lines` · Select unique lines
9. `m08.text-processing.replace-text` · Replace text
10. `m08.text-processing.select-fields` · Select fields

### Streams and pipelines (8)

`m08.streams-pipelines` · M02 streams/redirection/pipelines; M07 P06/P08

1. `m08.streams-pipelines.write-stdout` · Write stdout
2. `m08.streams-pipelines.write-stderr` · Write stderr
3. `m08.streams-pipelines.redirect-stdout` · Redirect stdout
4. `m08.streams-pipelines.append-stdout` · Append stdout
5. `m08.streams-pipelines.redirect-stderr` · Redirect stderr
6. `m08.streams-pipelines.merge-streams` · Merge streams
7. `m08.streams-pipelines.pipe-output` · Pipe output
8. `m08.streams-pipelines.provide-stdin` · Provide standard input

### Environment and configuration (8)

`m08.environment-config` · M03 environment/PATH/scope/profiles/aliases/history; M07 P03

1. `m08.environment-config.read-env` · Read environment variable
2. `m08.environment-config.set-session-env` · Set session environment
3. `m08.environment-config.unset-session-env` · Unset session variable
4. `m08.environment-config.list-env` · List environment variables safely
5. `m08.environment-config.inspect-path` · Inspect PATH
6. `m08.environment-config.prepend-child-path` · Prepend isolated child PATH
7. `m08.environment-config.inspect-profile` · Inspect profile location
8. `m08.environment-config.inspect-history` · Inspect fictional session history

### Processes and jobs (8)

`m08.process-job-control` · M04 processes/jobs/stop-process; M06 S3; M07 P06

1. `m08.process-job-control.list-processes` · List processes
2. `m08.process-job-control.inspect-process` · Inspect selected process
3. `m08.process-job-control.start-child` · Start owned child
4. `m08.process-job-control.start-background` · Start background job
5. `m08.process-job-control.list-jobs` · List shell jobs
6. `m08.process-job-control.wait-child` · Wait for owned child
7. `m08.process-job-control.receive-job-output` · Receive job output
8. `m08.process-job-control.stop-owned-child` · Stop owned child safely

### Permissions and identity (8)

`m08.permissions-identity` · M04 permissions/identity; M01 metadata-links

1. `m08.permissions-identity.current-user` · Inspect current user
2. `m08.permissions-identity.user-id` · Inspect user identifier
3. `m08.permissions-identity.group-memberships` · Inspect group memberships
4. `m08.permissions-identity.effective-identity` · Inspect effective identity
5. `m08.permissions-identity.inspect-mode` · Inspect permission mode
6. `m08.permissions-identity.inspect-owner` · Inspect owner
7. `m08.permissions-identity.inspect-acl` · Inspect ACL
8. `m08.permissions-identity.inspect-access` · Inspect effective access constraints

### System and resources (8)

`m08.system-resources` · M04 system-info; M07 P07

1. `m08.system-resources.os-version` · Inspect OS version
2. `m08.system-resources.kernel-version` · Inspect kernel version
3. `m08.system-resources.architecture` · Inspect architecture
4. `m08.system-resources.hostname` · Inspect host name
5. `m08.system-resources.cpu-info` · Inspect CPU information
6. `m08.system-resources.memory-info` · Inspect memory information
7. `m08.system-resources.disk-space` · Inspect disk free space
8. `m08.system-resources.uptime` · Inspect uptime

### Network diagnostics (8)

`m08.network` · M04 network-diagnostics; local read-only

1. `m08.network.local-addresses` · Inspect local addresses
2. `m08.network.interface-state` · Inspect interface state
3. `m08.network.local-routes` · Inspect local routes
4. `m08.network.dns-config` · Inspect DNS configuration
5. `m08.network.resolve-local-name` · Resolve local name
6. `m08.network.loopback-reachability` · Check loopback reachability
7. `m08.network.list-listeners` · List local listeners
8. `m08.network.check-owned-port` · Check owned loopback port

### Archives and integrity (8)

`m08.archive-integrity` · M07 P05 binary oracle (not archive/hash evidence); proposed A1/A2

1. `m08.archive-integrity.create-archive` · Create archive
2. `m08.archive-integrity.list-archive` · List archive members
3. `m08.archive-integrity.extract-archive` · Extract trusted archive
4. `m08.archive-integrity.compress-file` · Compress single file
5. `m08.archive-integrity.decompress-file` · Decompress single file
6. `m08.archive-integrity.compute-sha256` · Compute SHA-256
7. `m08.archive-integrity.verify-sha256` · Verify expected SHA-256
8. `m08.archive-integrity.compare-bytes` · Compare file bytes

### Scripting and control flow (8)

`m08.scripting-control` · M05 S1-S5; M07 P08

1. `m08.scripting-control.run-fixed-script` · Run fixed script
2. `m08.scripting-control.read-arguments` · Read arguments
3. `m08.scripting-control.inspect-exit-status` · Inspect exit status
4. `m08.scripting-control.conditional-branch` · Conditional branch
5. `m08.scripting-control.iterate-values` · Iterate values
6. `m08.scripting-control.define-function` · Define reusable function or routine
7. `m08.scripting-control.handle-failure` · Handle failure
8. `m08.scripting-control.dry-run-guard` · Guard dry-run and apply

### Developer workflows (8)

`m08.developer-workflows` · M06 S1-S4; M07 P06/P07/P08; optional Git/Python/editor

1. `m08.developer-workflows.inspect-workspace` · Inspect workspace layout
2. `m08.developer-workflows.discover-runtime` · Discover optional runtime
3. `m08.developer-workflows.run-local-app` · Run local application
4. `m08.developer-workflows.inspect-git-status` · Inspect Git status
5. `m08.developer-workflows.inspect-git-diff` · Inspect Git diff
6. `m08.developer-workflows.inspect-json` · Inspect JSON data
7. `m08.developer-workflows.inspect-csv` · Inspect CSV data
8. `m08.developer-workflows.record-reproducibility` · Record reproducibility context

## Architecture and record contract

Canonical machine inventory: proposed `curriculum/command-catalog.json` and independent `schemas/command-catalog.schema.json` (catalog schema 1.0.0 proposed, not a change to manifest schema 0.2.0). Exactly 120 ordered records, categoryId/order/intentId, localized en/pt-BR/es title, intent, explanation, effect and caution; per-variant environment ID, syntax, parameters, dependencies, input/output type, status/error semantics, example/fixture, side effects and evidence. Stable unique variant IDs; six environment cells per operation (720 classification cells, not 720 tests), optional variants separately identified. Multiple variants may share an intent but never conflate output or error semantics. JSON is the canonical structured inventory; localized Markdown is the learning source/view. Each of 42 reserved files has exact title, locale links, objectives, operation headings with stable IDs in canonical order, visible descriptions, syntax/parameters/output/errors/effects/safety/evidence, and same-locale navigation. Deterministic projection of shared machine fields and comparison against Markdown, with manual semantic translation review. No hidden prose, unsafe path or untracked extra publication. No new navigation IDs; 14 statuses only after all 42 files and catalog validate; 80 published/8 planned and 240 localized curricular files are future targets. M09 remains absent.

## Compatibility and evidence

Six exact environments: Ubuntu Bash (GNU); macOS Bash and Zsh (BSD); Windows CMD, Windows PowerShell 5.1, PowerShell 7. Separate variants for different external tools/versions, flags, encoding, exit vs error records and text vs objects. Status vocabulary: native-verified (exact matching actual proof), documentary (explained but not executed), unverified (unknown/no sufficient evidence), unavailable (explicit documented applicability and reason), planned-native (preflight only; unresolved at closure for mandatory cases). Optional tools/dependencies are explicit and do not imply native verification. Every cell has rationale, source and scope; verified native requires exact OS/shell/version/resolved tool, fixed command/phase, fixture, observed result/status, oracle and CI job/commit path. Reuse M00–M07 only by exact semantic, syntax, parameter and environment match, link baseline evidence and candidate actual rerun; a category mapping is a lookup hint, not evidence. No alias, runner label, version probe or Python emulation as proxy. Git Bash/WSL/emulators and optional tools remain documentary/unverified absent exact evidence; no universal cross-platform claim.

## Safety and representative gap coverage

No arbitrary Markdown/JSON execution, install, admin, secrets, real user files, external network, persistent environment/profile/history mutations or destructive examples on real targets. Use fixed trusted argv, isolated fictional fixture and explicit preconditions, reject traversal/link/junction/occupied destinations, bounded subprocess, cleanup and independent oracle; sensitive outputs redacted. Permissions/identity and network categories read-only, local loopback only, own child process only. CMD taskkill illustrative under prior limitation. Existing PS5.1 jobs/stop illustrative and scheduling documentary. Private single writer, no hostile-concurrency atomicity or hostile-code sandbox; atime/cache excluded and sampled output bound. Archive examples only own generated archives in disposable workspace, no arbitrary archives; prevent path traversal and link members, preflight before extraction. A1 archive roundtrip (create/extract, inspect exact member names/bytes independently, occupied destination rejected before write, missing source negative, source/sentinel unchanged) and A2 SHA-256 (known bytes, exact digest, equal-length changed bytes rejected, missing file negative, cleanup) are proposed mandatory gap groups, six environments each, 12 planned slots (Ubuntu 2/macOS 4/Windows 6). POSIX tar GNU/BSD, CMD system tar.exe, PS 5.1/7 Compress-Archive/Expand-Archive on ordinary visible fixtures; SHA-256 GNU sha256sum, macOS shasum, CMD local certutil hashfile, PS Get-FileHash. Resolve and verify exact availability in 10C, no install; if missing or unsafe HOLD for explicit revised coverage, no fabricated success. Archive format/tool distinctions remain explicit; list/compress variants not automatically covered by roundtrip. Compare digest and bytes with Python stdlib independent oracle, not substitute for native command. Existing M07 P05 binary copy does not establish archive/hash coverage. No artificial quota; any further material gap requires explicit coverage proposal, not silent downgrade.

## Tasks and acceptance criteria

- T01 · 10A verify baseline and record Sprint 09 closure; specify inventory, schema and compatibility, scope approval.
- T02 · 10B materialize all 42 Markdown files and canonical catalog/schema; strict reference-category and catalog validator using existing parser/stdlib; positive and discriminating negative fixtures; only 14 manifest statuses; preserve 166 existing methods per runner, adapt publication expectations only.
- T03 · 10C map exact existing evidence, implement fixed A1/A2 and discriminating tests; add at most one dedicated quality step if required; register new spec locale group in bootstrap validator; draft PR, no unreviewed scope expansion.
- T04 · 10D actual three-runner logs and exact-HEAD Codex; remediate findings with authorization; independent final pre-merge audit, AC01–22.
- T05 · 10E separate expected-HEAD squash approval, ready/automatic Codex if triggered, signed main identical tree, sole parent, auto-delete branch, governance; separate actual post-merge validation and closure.

- [ ] AC-10.01: Sprint 09 official closure verified.
- [ ] AC-10.02: Exact baseline, signature and governance preserved.
- [ ] AC-10.03: Trilingual specification and 120 proposed IDs approved.
- [ ] AC-10.04: 14 canonical categories/counts/order unchanged.
- [ ] AC-10.05: 42 localized files tracked regular and complete.
- [ ] AC-10.06: 198 previous curricular blobs unchanged.
- [ ] AC-10.07: 120 unique intent records, exact category allocations and order.
- [ ] AC-10.08: Catalog schema and manifest 0.2.0 independent, strict parse.
- [ ] AC-10.09: Locale parity, titles, objectives, paths and navigation.
- [ ] AC-10.10: 80 published/8 planned; only 14 status changes.
- [ ] AC-10.11: Structured fields and 720 classified environment cells, no false equivalence.
- [ ] AC-10.12: Exact evidence provenance and matching claims.
- [ ] AC-10.13: GNU/BSD and text/object/version/encoding/error distinctions.
- [ ] AC-10.14: Safety, least privilege and disposable examples.
- [ ] AC-10.15: A1 archive gap native outcomes and independent oracle.
- [ ] AC-10.16: A2 digest gap native outcomes and independent oracle.
- [ ] AC-10.17: Documentary/unverified/unavailable/optional classifications justified, no native credit.
- [ ] AC-10.18: Reference validator rejects malformed, missing, duplicate, wrong-order and unsafe records.
- [ ] AC-10.19: Positive/negative tests discriminate and all historical methods preserved.
- [ ] AC-10.20: Historical M00–M07 gates and findings/exceptions preserved.
- [ ] AC-10.21: Actual three-runner CI and mandatory native slots pass.
- [ ] AC-10.22: Exact-HEAD Codex and independent final audit.
- [ ] AC-10.23: Authorized verified squash.
- [ ] AC-10.24: Actual post-merge validation and official closure.

## Governance and exclusions

AC-10.01–24 OPEN for formal adjudication. No publication, runtime, tests or CI executed in 10A. Retain 27 historical CLOSED findings, CR-06.01/CR-09.01/CI-09.01/CI-09.02 CLOSED, CI-06.01–02 PASS, CI-06.03 approved coverage exception, M04-01–02 PASS/M04-03 conditional PASS, OBS-07.01/OBS-08.01 OPEN; original CMD mechanism not isolated. No separate security review claimed. No M09/other guides/site/Hub/release change. No PR until authorized implementation; no direct main push, bypass, force or automatic merge.

## Sprint 10B implementation record

10A specification approved by the maintainer. Candidate materialization: 120 approved intent IDs, 14 categories, 42 localized pages, 360 operation presentations and 2,160 variant presentations. Catalog schema 1.0.0 is independent of manifest contract 0.2.0. Exactly 14 M08 status fields transition to published; candidate 80/8, main remains 66/22. No change to the previous 198 curricular files. Classification: 643 documentary, 51 unverified, 2 unavailable (direct shell facility), 24 planned-native, 0 native-verified; lookup-only references are not native evidence. A1/A2 remain reserved for 10C (12 planned slots).

Structural checks of actual staged content: schema and canonical inventory, exact manifest transition, all 42 pages and 453 internal links, deterministic projection, 20 negative catalog mutations rejected. Python source compilation and sampled actual first-operation projection in three locales passed; four new test methods passed on an isolated synthetic fixture using the new validator and schema. Full checkout was blocked by GitHub DNS resolution; no full repository suite or native execution claimed. Historical 166 methods/runner and 498 accepted executions retained as baseline; 170 methods/runner and 510 executions are projections only. Semantic/native review remains pending. All formal AC-10.01–24 adjudications remain open.

Preserve the 27 closed historical findings, CR-09.01, CI-09.01/02 closed, OBS-07.01/08.01 open and all historical exceptions, including the unresolved internal CMD cause. No PR, CI, merge, release or A1/A2 execution in 10B. 10C requires explicit authorization and exact evidence mapping, fixed native cases and draft PR with CI; 10D independently adjudicates evidence.

- Catalog: `0a112c1f60c28f87f747e2e6809408a95ab845d5`
- Schema: `f49e46c634880bc25217c736702333e0a7be78a0`
- Manifest: `0b1179ffce69dd4ee86651de425f193afb46fdaa`
- Validator: `ad7ca30ddc6c159fb72a2a6c5ac3a610d21b2a45`
- Curriculum validator: `0e7be711fdd88abcdb8c23f889b1b04d5d4b6610`
- Curriculum tests: `ed45f82482a7293b94523ddc48628140cc1b85e2`
- Catalog tests: `3ec9355b4c44b6b30149e0bc9e09f7d8ec35702d`

## Sprint 10C implementation record

Authorized implementation only; AC-10.01–24 remain open for independent adjudication. Baseline main 2d37762c6d74112c6d29246b352d16b4594b3d04, 10B parent 8eeb4b277e3c82a254b968c0ab57c64082e85609, Ruleset 28407104, Sprint 09 closure 7485729636. Read the actual three historical runner logs (1,035 Ubuntu; 1,342 macOS; 1,740 Windows lines) and fixed M00–M07 sources. [Evidence map](evidence-map.json): all 720 cells, 615 related-source-only, 22 lexical hints, six exact baseline candidates with source/phase/oracle/log coordinates, 53 no exact variant, 24 planned-gap cells. No transferred native credit. Six candidates: CMD cd, POSIX id -u (three), CMD ver for OS version, Ubuntu ss -ltn. Candidate rerun, exact tool/runtime and semantic scope still require review. The remaining references are not claimed exact matches. Three localized semantic refinements: CMD OS build vs independent shell version, POSIX effective UID vs Windows SID, Windows environment architecture vs independently verified native host architecture. Exactly nine M08 pages updated, other 33 unchanged; same 120 IDs/720 cells/statuses and no new navigation entries.

A1/A2 fixed harness: 12 mandatory slots (2 Ubuntu/4 macOS/6 Windows); 52 scenario calls (9/18/25), six shell probes and 12 tool/module probes planned. A1 create/extract/occupied/missing-source per environment; native guarded negative phases reject before writes, not alleged tar/ZIP writer errors. Independent bounded TAR/ZIP exact member names/types/sizes/bytes; no Python extraction, no external archive or network. Trusted self-created archives only; fixed private workspace, retained identities, source and sentinel preservation, exact restored bytes, guarded cleanup. A2 POSIX/PS digest-good, verify-good, digest-changed, verify-changed, missing; CMD digest-good, digest-changed, missing and independent digest comparison (not a native certutil mismatch exit). Native observations, actual digest strings and exact script SHA-256 are logged; fixed expected digest and independent stdlib oracle, equal-length abc/abd contrast. Windows certutil exact file-version resource + binary fingerprint; tool/module availability and Windows/macOS execution are pending CI. No installation or scope downgrade; unavailable or incorrect mandatory slot HOLD. No claim for arbitrary hostile archives or concurrent writers, atime/cache excluded; bounded sampled output.

Actual local evidence: extracted exact oracle segment from harness (6,539 ASCII characters, FNV-1a 9acbc571; identity check, not a security hash), compiled segment, 27 positive controls, 68 rejected synthetic contrasts, seven supplemental GNU utility calls against the exact oracles. Full checkout failed DNS resolution; full candidate source compilation and entire unit suite not executed locally. Seven new unittest methods added, not claimed passed; 166 historical + four 10B + seven 10C = 177 methods/runner and 531 executions projected, 60 workflow steps projected. Separate structural check of nine changed pages against deterministic projection, 720-cell map and catalog schema: zero errors. Native CI and Codex review pending independent 10D. No full semantic/runtime equivalence claim. Preserve all 198 older curricular blobs, 42 M08 files, 88 IDs/264 paths, 80 published/8 planned in candidate, Standard 0.2.0, 27 historical findings closed, CR-09.01/CI-09.01/CI-09.02 closed, OBS-07.01/08.01 open and all previous coverage exceptions. No merge, release, Sprint 11 or ready transition.

- Catalog: `063951f0f5e21d11541ed78ef3d9430f5481c949`
- Evidence map: `718b2906b56f9e665b604e7cdfbc89ba5c14ab8c`
- Native harness: `b0fcf21a53ac9fac85a5fbe7e2e63fce8253c541`
- Tests: `92572614709334229ddf5c476373da51c5bafb03`
- Workflow: `3b0778cb499ba3fcdcdd474db844ff595ee69622`
- Bootstrap: `5d055e3894d8af9a1437dda28177a4161d0a3a65`
