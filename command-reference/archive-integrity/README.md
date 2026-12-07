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

- **ubuntu-bash** · `m08.archive-integrity.create-archive.ubuntu-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.create-archive.macos-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.create-archive.macos-zsh` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.create-archive.windows-cmd` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar.exe -cf demo.tar demo`
  - Fixed operands: `-cf demo.tar demo`
  - Dependencies: `tar.exe` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.create-archive.windows-powershell-5.1` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `Compress-Archive -Path demo -DestinationPath demo.zip`
  - Fixed operands: `-Path demo -DestinationPath demo.zip`
  - Dependencies: `Compress-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.create-archive.windows-powershell-7` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `Compress-Archive -Path demo -DestinationPath demo.zip`
  - Fixed operands: `-Path demo -DestinationPath demo.zip`
  - Dependencies: `Compress-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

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
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract.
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

- **ubuntu-bash** · `m08.archive-integrity.extract-archive.ubuntu-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.extract-archive.macos-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.extract-archive.macos-zsh` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.extract-archive.windows-cmd` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `tar.exe -xf demo.tar -C fresh`
  - Fixed operands: `-xf demo.tar -C fresh`
  - Dependencies: `tar.exe` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.extract-archive.windows-powershell-5.1` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh`
  - Fixed operands: `-LiteralPath demo.zip -DestinationPath fresh`
  - Dependencies: `Expand-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.extract-archive.windows-powershell-7` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `Expand-Archive -LiteralPath demo.zip -DestinationPath fresh`
  - Fixed operands: `-LiteralPath demo.zip -DestinationPath fresh`
  - Dependencies: `Expand-Archive` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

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

- **ubuntu-bash** · `m08.archive-integrity.compute-sha256.ubuntu-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `sha256sum note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `sha256sum` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.compute-sha256.macos-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `shasum -a 256 note.txt`
  - Fixed operands: `-a 256 note.txt`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.compute-sha256.macos-zsh` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `shasum -a 256 note.txt`
  - Fixed operands: `-a 256 note.txt`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.compute-sha256.windows-cmd` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `certutil -hashfile note.txt SHA256`
  - Fixed operands: `-hashfile note.txt SHA256`
  - Dependencies: `certutil.exe` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.compute-sha256.windows-powershell-5.1` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.compute-sha256.windows-powershell-7` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

### Verify expected SHA-256 (m08.archive-integrity.verify-sha256)

Compare the computed digest against the independent expected SHA-256 of exact abc bytes; the expected digest is not obtained from the target itself.

Details: CMD emits digest for independent comparison, not a mismatch status; PowerShell returns Boolean, not native exit status.

Fixture: note.txt exact ASCII bytes abc (no newline); copy.txt identical or independently changed; demo/ ordinary visible files. expected.sha256: fixed digest ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, two spaces, note.txt and LF. Outputs absent; extraction fresh pre-created empty and verified.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.archive-integrity.verify-sha256.ubuntu-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `sha256sum -c expected.sha256`
  - Fixed operands: `-c expected.sha256`
  - Dependencies: `sha256sum` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-bash** · `m08.archive-integrity.verify-sha256.macos-bash` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `shasum -a 256 -c expected.sha256`
  - Fixed operands: `-a 256 -c expected.sha256`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **macos-zsh** · `m08.archive-integrity.verify-sha256.macos-zsh` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `shasum -a 256 -c expected.sha256`
  - Fixed operands: `-a 256 -c expected.sha256`
  - Dependencies: `shasum` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-cmd** · `m08.archive-integrity.verify-sha256.windows-cmd` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `certutil -hashfile note.txt SHA256`
  - Fixed operands: `-hashfile note.txt SHA256`
  - Dependencies: `certutil.exe` · `tool`
  - Input: `fixture-path` · Output: `text:digest`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-5.1** · `m08.archive-integrity.verify-sha256.windows-powershell-5.1` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:Boolean`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`
- **windows-powershell-7** · `m08.archive-integrity.verify-sha256.windows-powershell-7` · `planned-native`. Mandatory A1/A2 gap coverage planned; no native credit yet.
  - Fixed invocation: `(Get-FileHash -LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Fixed operands: `-LiteralPath note.txt -Algorithm SHA256).Hash -ieq 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'`
  - Dependencies: `Get-FileHash` · `tool`
  - Input: `fixture-path` · Output: `object:Boolean`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m07.backup-restore-utility` · `lookup-only`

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
