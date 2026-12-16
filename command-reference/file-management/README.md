# File management

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare safe file creation, copy, move and removal operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Creating files and directories](../../modules/m01/create-files/README.md) · [Copying and moving](../../modules/m01/copy-move/README.md) · [Safe deletion](../../modules/m01/delete-safely/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Create directory (m08.file-management.create-directory)

Create a new empty child named fresh; its parent must be the verified workspace and the child absent.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.create-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mkdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `mkdir` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.create-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mkdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `mkdir` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.create-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mkdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `mkdir` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.create-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mkdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.create-directory.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `New-Item -ItemType Directory -Path fresh`
  - Fixed operands: `-ItemType Directory -Path fresh`
  - Dependencies: `New-Item` · `tool`
  - Input: `fixture-path` · Output: `object:DirectoryInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.create-directory.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `New-Item -ItemType Directory -Path fresh`
  - Fixed operands: `-ItemType Directory -Path fresh`
  - Dependencies: `New-Item` · `tool`
  - Input: `fixture-path` · Output: `object:DirectoryInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Create file (m08.file-management.create-file)

Create an empty fresh.txt only after checking it is absent; touch can change an existing timestamp.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.create-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `touch fresh.txt`
  - Fixed operands: `fresh.txt`
  - Dependencies: `touch` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.create-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `touch fresh.txt`
  - Fixed operands: `fresh.txt`
  - Dependencies: `touch` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.create-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `touch fresh.txt`
  - Fixed operands: `fresh.txt`
  - Dependencies: `touch` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.create-file.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type nul > fresh.txt`
  - Fixed operands: `nul > fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.create-file.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `New-Item -ItemType File -Path fresh.txt`
  - Fixed operands: `-ItemType File -Path fresh.txt`
  - Dependencies: `New-Item` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.create-file.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `New-Item -ItemType File -Path fresh.txt`
  - Fixed operands: `-ItemType File -Path fresh.txt`
  - Dependencies: `New-Item` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Write file (m08.file-management.write-file)

Write the literal demo to a new owned output; redirection truncates an existing target.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.write-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo > fresh.txt`
  - Fixed operands: `'%s\n' demo > fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.write-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo > fresh.txt`
  - Fixed operands: `'%s\n' demo > fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.write-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo > fresh.txt`
  - Fixed operands: `'%s\n' demo > fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.write-file.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo>fresh.txt`
  - Fixed operands: `demo>fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.write-file.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Content -LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Fixed operands: `-LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Dependencies: `Set-Content` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.write-file.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Content -LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Fixed operands: `-LiteralPath fresh.txt -Value 'demo' -Encoding ascii`
  - Dependencies: `Set-Content` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Append file content (m08.file-management.append-file)

Append one fictional record to an owned regular file; verify prior bytes and encoding.

Details: Append a new record only to an empty file or one whose prior bytes use a compatible encoding and end with a native newline; otherwise the new text joins the last record.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.append-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo >> note.txt`
  - Fixed operands: `'%s\n' demo >> note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.append-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo >> note.txt`
  - Fixed operands: `'%s\n' demo >> note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.append-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo >> note.txt`
  - Fixed operands: `'%s\n' demo >> note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.append-file.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo>>note.txt`
  - Fixed operands: `demo>>note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.append-file.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Add-Content -LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Fixed operands: `-LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Dependencies: `Add-Content` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.append-file.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Add-Content -LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Fixed operands: `-LiteralPath note.txt -Value 'demo' -Encoding ascii`
  - Dependencies: `Add-Content` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Copy file (m08.file-management.copy-file)

Copy a known regular source note.txt to an absent destination fresh.txt; verify exact bytes afterward.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.copy-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cp note.txt fresh.txt`
  - Fixed operands: `note.txt fresh.txt`
  - Dependencies: `cp` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.copy-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cp note.txt fresh.txt`
  - Fixed operands: `note.txt fresh.txt`
  - Dependencies: `cp` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.copy-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cp note.txt fresh.txt`
  - Fixed operands: `note.txt fresh.txt`
  - Dependencies: `cp` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.copy-file.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `copy /b note.txt fresh.txt`
  - Fixed operands: `/b note.txt fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.copy-file.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Copy-Item -LiteralPath note.txt -Destination fresh.txt`
  - Fixed operands: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencies: `Copy-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.copy-file.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Copy-Item -LiteralPath note.txt -Destination fresh.txt`
  - Fixed operands: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencies: `Copy-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Copy directory (m08.file-management.copy-directory)

Copy a small link-free demo tree to a new absent fresh directory; inspect tree and bytes independently.

Details: XCOPY /E /I skips hidden and system files without /H; keep the fixture to ordinary visible non-system entries and compare membership, empty directories and bytes.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.copy-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cp -R demo fresh`
  - Fixed operands: `-R demo fresh`
  - Dependencies: `cp` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.copy-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cp -R demo fresh`
  - Fixed operands: `-R demo fresh`
  - Dependencies: `cp` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.copy-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cp -R demo fresh`
  - Fixed operands: `-R demo fresh`
  - Dependencies: `cp` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.copy-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `xcopy demo fresh /E /I`
  - Fixed operands: `demo fresh /E /I`
  - Dependencies: `xcopy.exe` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.copy-directory.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Copy-Item -LiteralPath demo -Destination fresh -Recurse`
  - Fixed operands: `-LiteralPath demo -Destination fresh -Recurse`
  - Dependencies: `Copy-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.copy-directory.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Copy-Item -LiteralPath demo -Destination fresh -Recurse`
  - Fixed operands: `-LiteralPath demo -Destination fresh -Recurse`
  - Dependencies: `Copy-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Move file (m08.file-management.move-file)

Move the owned regular note.txt to absent fresh.txt inside the same workspace; verify both paths.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.move-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mv note.txt fresh.txt`
  - Fixed operands: `note.txt fresh.txt`
  - Dependencies: `mv` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.move-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mv note.txt fresh.txt`
  - Fixed operands: `note.txt fresh.txt`
  - Dependencies: `mv` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.move-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mv note.txt fresh.txt`
  - Fixed operands: `note.txt fresh.txt`
  - Dependencies: `mv` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.move-file.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `move note.txt fresh.txt`
  - Fixed operands: `note.txt fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.move-file.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Move-Item -LiteralPath note.txt -Destination fresh.txt`
  - Fixed operands: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencies: `Move-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.move-file.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Move-Item -LiteralPath note.txt -Destination fresh.txt`
  - Fixed operands: `-LiteralPath note.txt -Destination fresh.txt`
  - Dependencies: `Move-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Rename entry (m08.file-management.rename-entry)

Rename the owned regular file in its current directory; the new name must be unused.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.file-management.rename-entry.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mv note.txt renamed.txt`
  - Fixed operands: `note.txt renamed.txt`
  - Dependencies: `mv` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.rename-entry.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mv note.txt renamed.txt`
  - Fixed operands: `note.txt renamed.txt`
  - Dependencies: `mv` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.rename-entry.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `mv note.txt renamed.txt`
  - Fixed operands: `note.txt renamed.txt`
  - Dependencies: `mv` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.rename-entry.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ren note.txt renamed.txt`
  - Fixed operands: `note.txt renamed.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.rename-entry.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Rename-Item -LiteralPath note.txt -NewName renamed.txt`
  - Fixed operands: `-LiteralPath note.txt -NewName renamed.txt`
  - Dependencies: `Rename-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.rename-entry.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Rename-Item -LiteralPath note.txt -NewName renamed.txt`
  - Fixed operands: `-LiteralPath note.txt -NewName renamed.txt`
  - Dependencies: `Rename-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Remove file safely (m08.file-management.remove-file)

Remove exactly the disposable regular file fresh.txt after verifying its identity and type; no wildcard or recursive deletion.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Removes exactly the checked owned fixture.

Safety: Illustrative until independently verified owned regular file or empty directory. Reject links, junctions, wildcards and recursive force. Preserve external sentinel.

- **ubuntu-bash** · `m08.file-management.remove-file.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `rm -i fresh.txt`
  - Fixed operands: `-i fresh.txt`
  - Dependencies: `rm` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.remove-file.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `rm -i fresh.txt`
  - Fixed operands: `-i fresh.txt`
  - Dependencies: `rm` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.remove-file.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `rm -i fresh.txt`
  - Fixed operands: `-i fresh.txt`
  - Dependencies: `rm` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.remove-file.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `del /p fresh.txt`
  - Fixed operands: `/p fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.remove-file.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Remove-Item -LiteralPath fresh.txt -Confirm`
  - Fixed operands: `-LiteralPath fresh.txt -Confirm`
  - Dependencies: `Remove-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.remove-file.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Remove-Item -LiteralPath fresh.txt -Confirm`
  - Fixed operands: `-LiteralPath fresh.txt -Confirm`
  - Dependencies: `Remove-Item` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

### Remove empty directory (m08.file-management.remove-empty-directory)

Remove only the verified empty non-link fresh directory; never substitute a recursive force option.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned note.txt with fictional bytes and link-free demo/ tree. fresh or renamed destinations absent except explicitly existing append/delete fixture.

Effect: Removes exactly the checked owned fixture.

Safety: Illustrative until independently verified owned regular file or empty directory. Reject links, junctions, wildcards and recursive force. Preserve external sentinel.

- **ubuntu-bash** · `m08.file-management.remove-empty-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `rmdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `rmdir` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-bash** · `m08.file-management.remove-empty-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `rmdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `rmdir` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **macos-zsh** · `m08.file-management.remove-empty-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `rmdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `rmdir` · `tool`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-cmd** · `m08.file-management.remove-empty-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `rmdir fresh`
  - Fixed operands: `fresh`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-management.remove-empty-directory.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m01.create-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-management.remove-empty-directory.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m01.create-files` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../filesystem-navigation/README.md) · [Next](../file-search/README.md)
