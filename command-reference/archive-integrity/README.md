# Archives and integrity

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare archive and integrity verification operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Backup & Restore Utility](../../projects/backup-restore-utility/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Create archive (m08.archive-integrity.create-archive)

Create an archive of the small ordinary link-free demo tree at an absent path; TAR and ZIP formats are different.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Writes a bounded archive or restored fixture.

Safety: Only small self-created archive and exact known member allowlist. Reject traversal, absolute paths, links, junctions and occupied destinations before extraction. Bound size and compare bytes independently.

- **ubuntu-bash** · `m08.archive-integrity.create-archive.ubuntu-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A1 resolved=tar version=1.35`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-bash** · `m08.archive-integrity.create-archive.macos-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A1 resolved=bsdtar version=3.5.3`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-zsh** · `m08.archive-integrity.create-archive.macos-zsh` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A1 resolved=bsdtar version=3.5.3`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-cmd** · `m08.archive-integrity.create-archive.windows-cmd` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar.exe -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar.exe` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar.exe -cf demo.tar demo`
  - phase: `create, missing-source`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A1 resolved=tar.exe version=3.8.9`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-5.1** · `m08.archive-integrity.create-archive.windows-powershell-5.1` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Fixed operands: `-Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Dependencies: `Compress-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - phase: `create, missing-source`
  - runtime: `Windows; label=Windows PowerShell version=5.1.26100.33822 executable=trusted-resolved; label=Windows PowerShell group=A1 resolved=Microsoft.PowerShell.Archive version=1.0.1.0`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-7** · `m08.archive-integrity.create-archive.windows-powershell-7` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Fixed operands: `-Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - Dependencies: `Compress-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Compress-Archive -Path demo -DestinationPath demo.zip -ErrorAction Stop`
  - phase: `create, missing-source`
  - runtime: `Windows; label=PowerShell 7 version=7.6.10 executable=trusted-resolved; label=PowerShell 7 group=A1 resolved=Microsoft.PowerShell.Archive version=1.2.7`
  - observed: `create=0, missing-source=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`

### List archive members (m08.archive-integrity.list-archive)

Inspect member names of a known self-created archive without extracting; a listing is not validation of safe extraction.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.archive-integrity.list-archive.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tar -tf demo.tar`
  - Fixed operands: `-tf demo.tar`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.list-archive.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tar -tf demo.tar`
  - Fixed operands: `-tf demo.tar`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.list-archive.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tar -tf demo.tar`
  - Fixed operands: `-tf demo.tar`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.list-archive.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tar.exe -tf demo.tar`
  - Fixed operands: `-tf demo.tar`
  - Dependencies: `tar.exe` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.list-archive.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.list-archive.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

### Extract trusted archive (m08.archive-integrity.extract-archive)

Extract only the self-created verified archive into a new empty confined fresh directory after checking every member for traversal, links and exact allowlist.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Writes a bounded archive or restored fixture.

Safety: Only small self-created archive and exact known member allowlist. Reject traversal, absolute paths, links, junctions and occupied destinations before extraction. Bound size and compare bytes independently.

- **ubuntu-bash** · `m08.archive-integrity.extract-archive.ubuntu-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A1 resolved=tar version=1.35`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-bash** · `m08.archive-integrity.extract-archive.macos-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A1 resolved=bsdtar version=3.5.3`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **macos-zsh** · `m08.archive-integrity.extract-archive.macos-zsh` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A1 resolved=bsdtar version=3.5.3`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-cmd** · `m08.archive-integrity.extract-archive.windows-cmd` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `tar.exe -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar.exe` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `tar.exe -xf demo.tar -C fresh`
  - phase: `extract, occupied`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A1 resolved=tar.exe version=3.8.9`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-5.1** · `m08.archive-integrity.extract-archive.windows-powershell-5.1` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Fixed operands: `-LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Dependencies: `Expand-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - phase: `extract, occupied`
  - runtime: `Windows; label=Windows PowerShell version=5.1.26100.33822 executable=trusted-resolved; label=Windows PowerShell group=A1 resolved=Microsoft.PowerShell.Archive version=1.0.1.0`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`
- **windows-powershell-7** · `m08.archive-integrity.extract-archive.windows-powershell-7` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Fixed operands: `-LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - Dependencies: `Expand-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh -ErrorAction Stop`
  - phase: `extract, occupied`
  - runtime: `Windows; label=PowerShell 7 version=7.6.10 executable=trusted-resolved; label=PowerShell 7 group=A1 resolved=Microsoft.PowerShell.Archive version=1.2.7`
  - observed: `extract=0, occupied=2; actual-archive,exact-members-bytes,preflight,native-extract,occupied-missing-rejected,source-sentinel-unchanged,cleanup`
  - oracle: `Python stdlib bounded TAR/ZIP member type/name/size/byte oracle; exact Tree.expect before/after; source, sentinel and cleanup; negative guard status 2 before write.`

### Compress single file (m08.archive-integrity.compress-file)

Compress one owned regular file without removing the source; the output format is gzip, not a directory archive.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Writes a bounded archive or restored fixture.

Safety: Only small self-created archive and exact known member allowlist. Reject traversal, absolute paths, links, junctions and occupied destinations before extraction. Bound size and compare bytes independently.

- **ubuntu-bash** · `m08.archive-integrity.compress-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `gzip -c note.txt > fresh.gz`
  - Fixed operands: `-c note.txt > fresh.gz`
  - Dependencies: `gzip` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compress-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `gzip -c note.txt > fresh.gz`
  - Fixed operands: `-c note.txt > fresh.gz`
  - Dependencies: `gzip` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compress-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `gzip -c note.txt > fresh.gz`
  - Fixed operands: `-c note.txt > fresh.gz`
  - Dependencies: `gzip` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compress-file.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compress-file.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compress-file.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

### Decompress single file (m08.archive-integrity.decompress-file)

Decode only the known small self-created gzip into a new owned file; verify exact bytes and bounded size.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Writes a bounded archive or restored fixture.

Safety: Only small self-created archive and exact known member allowlist. Reject traversal, absolute paths, links, junctions and occupied destinations before extraction. Bound size and compare bytes independently.

- **ubuntu-bash** · `m08.archive-integrity.decompress-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `gzip -dc fresh.gz > restored.txt`
  - Fixed operands: `-dc fresh.gz > restored.txt`
  - Dependencies: `gzip` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.decompress-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `gzip -dc fresh.gz > restored.txt`
  - Fixed operands: `-dc fresh.gz > restored.txt`
  - Dependencies: `gzip` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.decompress-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `gzip -dc fresh.gz > restored.txt`
  - Fixed operands: `-dc fresh.gz > restored.txt`
  - Dependencies: `gzip` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.decompress-file.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.decompress-file.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.decompress-file.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

### Compute SHA-256 (m08.archive-integrity.compute-sha256)

Compute SHA-256 of note.txt with exact bytes abc and no newline; parse the digest, not localized surrounding text.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.archive-integrity.compute-sha256.ubuntu-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `sha256sum note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `sha256sum` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `sha256sum note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A2 resolved=sha256sum version=0.10.0`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-bash** · `m08.archive-integrity.compute-sha256.macos-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `shasum -a 256 note.txt`
  - Fixed operands: `-a 256 note.txt`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A2 resolved=shasum version=6.02`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-zsh** · `m08.archive-integrity.compute-sha256.macos-zsh` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `shasum -a 256 note.txt`
  - Fixed operands: `-a 256 note.txt`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 note.txt`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A2 resolved=shasum version=6.02`
  - observed: `digest-good=0, digest-changed=0, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **windows-cmd** · `m08.archive-integrity.compute-sha256.windows-cmd` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `certutil -hashfile note.txt SHA256`
  - Fixed operands: `-hashfile note.txt SHA256`
  - Dependencies: `certutil.exe` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `certutil -hashfile note.txt SHA256`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A2 resolved=certutil.exe version=10.0.26100.33822 host-build=10.0.26100.33828 binary-sha256=473ffcad03b90d5bde3efeff81e362a2c28c7214fdebb3b6a43a52307a59f496`
  - observed: `digest-good=0, digest-changed=0, missing=2147942402; observed-sha256,known-bytes,same-size-change,missing-rejected,independent-comparison,source-sentinel-unchanged,cleanup`
  - oracle: `certutil native digest only; independent Python hashlib and fixed expected digest comparison; changed status 0 with digest-rejected; missing status 2147942402; exact state/sentinel/cleanup.`
- **windows-powershell-5.1** · `m08.archive-integrity.compute-sha256.windows-powershell-5.1` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo`
  - observed: `abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 639); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`
- **windows-powershell-7** · `m08.archive-integrity.compute-sha256.windows-powershell-7` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo`
  - observed: `abc=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad (System.String, status 0, log line 641); abd=a52d159f262b2c6ddb724a61840befc36eb30c88877a4030b65cbe86298449c9 (System.String, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`

### Verify expected SHA-256 (m08.archive-integrity.verify-sha256)

Compare the computed digest against the independent expected SHA-256 of exact abc bytes; the expected digest is not obtained from the target itself.

Details: CMD emits digest for independent comparison, not a mismatch status; PowerShell returns Boolean, not native exit status.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.archive-integrity.verify-sha256.ubuntu-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `sha256sum -c expected.sha256`
  - Fixed operands: `-c expected.sha256`
  - Dependencies: `sha256sum` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104605`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `sha256sum -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `Ubuntu; label=Bash version=5.3.9 executable=trusted-resolved; label=Bash group=A2 resolved=sha256sum version=0.10.0`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-bash** · `m08.archive-integrity.verify-sha256.macos-bash` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `shasum -a 256 -c expected.sha256`
  - Fixed operands: `-a 256 -c expected.sha256`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `macOS; label=Bash version=3.2.57 executable=trusted-resolved; label=Bash group=A2 resolved=shasum version=6.02`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **macos-zsh** · `m08.archive-integrity.verify-sha256.macos-zsh` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `shasum -a 256 -c expected.sha256`
  - Fixed operands: `-a 256 -c expected.sha256`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538103882`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `shasum -a 256 -c expected.sha256`
  - phase: `verify-good, verify-changed, missing`
  - runtime: `macOS; label=Zsh version=5.9 executable=trusted-resolved; label=Zsh group=A2 resolved=shasum version=6.02`
  - observed: `verify-good=0, verify-changed=1, missing=1; observed-sha256,known-bytes,same-size-change,missing-rejected,native-verification,source-sentinel-unchanged,cleanup`
  - oracle: `Independent Python hashlib and fixed expected digest; native checksum verification status 0/1 and output oracle. Exact state, sentinel and cleanup.`
- **windows-cmd** · `m08.archive-integrity.verify-sha256.windows-cmd` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `certutil -hashfile note.txt SHA256`
  - Fixed operands: `-hashfile note.txt SHA256`
  - Dependencies: `certutil.exe` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48083642831`
  - jobId: `147538104732`
  - commit: `07bdf124fccf4b2ee57e3ff5283ac429d3871071`
  - command: `certutil -hashfile note.txt SHA256`
  - phase: `digest-good, digest-changed, missing`
  - runtime: `Windows; label=CMD version=10.0.26100.33828 executable=trusted-resolved; label=CMD group=A2 resolved=certutil.exe version=10.0.26100.33822 host-build=10.0.26100.33828 binary-sha256=473ffcad03b90d5bde3efeff81e362a2c28c7214fdebb3b6a43a52307a59f496`
  - observed: `digest-good=0, digest-changed=0, missing=2147942402; observed-sha256,known-bytes,same-size-change,missing-rejected,independent-comparison,source-sentinel-unchanged,cleanup; independent comparison, shared digest calls`
  - oracle: `certutil native digest only; independent Python hashlib and fixed expected digest comparison; changed status 0 with digest-rejected; missing status 2147942402; exact state/sentinel/cleanup.`
- **windows-powershell-5.1** · `m08.archive-integrity.verify-sha256.windows-powershell-5.1` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:Boolean`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; Windows PowerShell 5.1.26100.33822; Microsoft.PowerShell.Utility 3.1.0.0; FunctionInfo`
  - observed: `abc=True (System.Boolean, status 0, log line 639); abd=False (System.Boolean, status 0, log line 640); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`
- **windows-powershell-7** · `m08.archive-integrity.verify-sha256.windows-powershell-7` · `native-verified`. Exact actual native evidence required.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:Boolean`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `native` · `m08.archive-integrity` · `exact-native`
  - runId: `48214033410`
  - jobId: `147997171479`
  - commit: `e05fbd97117b6b74c8ddacf237dab744e82b9d3e`
  - command: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - phase: `literal abc, literal abd`
  - runtime: `Windows; PowerShell 7 7.6.10; Microsoft.PowerShell.Utility 7.0.0.0; CmdletInfo`
  - observed: `abc=True (System.Boolean, status 0, log line 641); abd=False (System.Boolean, status 0, log line 642); resolution unique, source/sentinel unchanged, cleanup verified`
  - oracle: `Independent Python hashlib on fixed ASCII abc/abd, exact expected SHA-256 and real String/Boolean types before serialization; status 0 and empty stderr required; source, sentinel and cleanup verified. No literal missing-file evaluation.`

### Compare file bytes (m08.archive-integrity.compare-bytes)

Compare two small regular fixtures byte for byte; difference and read failure are distinct outcomes.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.archive-integrity.compare-bytes.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cmp note.txt copy.txt`
  - Fixed operands: `note.txt copy.txt`
  - Dependencies: `cmp` · `tool`
  - Input: `fixture-path` · Output: `status`
  - Outcome / error: Distinguish equality, difference and read failure; check specific tool status, not just absence of text.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compare-bytes.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cmp note.txt copy.txt`
  - Fixed operands: `note.txt copy.txt`
  - Dependencies: `cmp` · `tool`
  - Input: `fixture-path` · Output: `status`
  - Outcome / error: Distinguish equality, difference and read failure; check specific tool status, not just absence of text.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compare-bytes.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cmp note.txt copy.txt`
  - Fixed operands: `note.txt copy.txt`
  - Dependencies: `cmp` · `tool`
  - Input: `fixture-path` · Output: `status`
  - Outcome / error: Distinguish equality, difference and read failure; check specific tool status, not just absence of text.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compare-bytes.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `fc /b note.txt copy.txt`
  - Fixed operands: `/b note.txt copy.txt`
  - Dependencies: `fc.exe` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Distinguish equality, difference and read failure; check specific tool status, not just absence of text.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compare-bytes.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compare-bytes.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../network/README.md) · [Next](../scripting-control/README.md)
