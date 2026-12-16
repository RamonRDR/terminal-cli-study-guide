# Filesystem and navigation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare navigation and inspection operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Directory navigation](../../modules/m01/navigation/README.md) · [Directory listing](../../modules/m01/listing/README.md) · [Paths and locations](../../modules/m01/paths/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Current directory (m08.filesystem-navigation.current-directory)

Print or inspect the current working directory; a PowerShell location can be provider-specific.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.current-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.current-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.current-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwd`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.current-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.current-directory.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Location`
  - Fixed operands: `(none)`
  - Dependencies: `Get-Location` · `tool`
  - Input: `path/session` · Output: `object:PathInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.current-directory.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Location`
  - Fixed operands: `(none)`
  - Dependencies: `Get-Location` · `tool`
  - Input: `path/session` · Output: `object:PathInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### Change directory (m08.filesystem-navigation.change-directory)

Enter the existing fictional demo directory; CMD /d also changes the drive.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.filesystem-navigation.change-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd demo`
  - Fixed operands: `demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.change-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd demo`
  - Fixed operands: `demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.change-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd demo`
  - Fixed operands: `demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.change-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd /d demo`
  - Fixed operands: `/d demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.change-directory.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Location -LiteralPath demo`
  - Fixed operands: `-LiteralPath demo`
  - Dependencies: `Set-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.change-directory.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Location -LiteralPath demo`
  - Fixed operands: `-LiteralPath demo`
  - Dependencies: `Set-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### Go to parent directory (m08.filesystem-navigation.parent-directory)

Move one level up from a child of the disposable workspace; never assume the destination is confined without checking.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.filesystem-navigation.parent-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd ..`
  - Fixed operands: `..`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.parent-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd ..`
  - Fixed operands: `..`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.parent-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd ..`
  - Fixed operands: `..`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.parent-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd ..`
  - Fixed operands: `..`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.parent-directory.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Location ..`
  - Fixed operands: `..`
  - Dependencies: `Set-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.parent-directory.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Location ..`
  - Fixed operands: `..`
  - Dependencies: `Set-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### Go to home directory (m08.filesystem-navigation.home-directory)

Resolve and enter a deliberately isolated home, not the real user home; CMD and PowerShell use different environment syntax.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.filesystem-navigation.home-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd "$HOME"`
  - Fixed operands: `"$HOME"`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.home-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd "$HOME"`
  - Fixed operands: `"$HOME"`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.home-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd "$HOME"`
  - Fixed operands: `"$HOME"`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.home-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cd /d "%USERPROFILE%"`
  - Fixed operands: `/d "%USERPROFILE%"`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.home-directory.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Location -LiteralPath $env:USERPROFILE`
  - Fixed operands: `-LiteralPath $env:USERPROFILE`
  - Dependencies: `Set-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.home-directory.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Set-Location -LiteralPath $env:USERPROFILE`
  - Fixed operands: `-LiteralPath $env:USERPROFILE`
  - Dependencies: `Set-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### List directory (m08.filesystem-navigation.list-directory)

List immediate children of demo; formatting and inclusion of hidden entries vary.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.list-directory.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls demo`
  - Fixed operands: `demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-directory.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls demo`
  - Fixed operands: `demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-directory.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls demo`
  - Fixed operands: `demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-directory.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir demo`
  - Fixed operands: `demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-directory.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo`
  - Fixed operands: `-LiteralPath demo`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `path/session` · Output: `object:FileSystemInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-directory.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo`
  - Fixed operands: `-LiteralPath demo`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `path/session` · Output: `object:FileSystemInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### List hidden entries (m08.filesystem-navigation.list-hidden)

Include hidden entries in the listing; POSIX dot names and Windows attributes differ.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.list-hidden.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -a demo`
  - Fixed operands: `-a demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-hidden.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -a demo`
  - Fixed operands: `-a demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-hidden.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -a demo`
  - Fixed operands: `-a demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-hidden.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir /a demo`
  - Fixed operands: `/a demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-hidden.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Force`
  - Fixed operands: `-LiteralPath demo -Force`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `path/session` · Output: `object:FileSystemInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-hidden.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Force`
  - Fixed operands: `-LiteralPath demo -Force`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `path/session` · Output: `object:FileSystemInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### List recursively (m08.filesystem-navigation.list-recursive)

Traverse an ordinary fixture directory tree without following links; inspect depth and output size.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.list-recursive.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -print`
  - Fixed operands: `demo -print`
  - Dependencies: `find` · `tool`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-recursive.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -print`
  - Fixed operands: `demo -print`
  - Dependencies: `find` · `tool`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-recursive.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -print`
  - Fixed operands: `demo -print`
  - Dependencies: `find` · `tool`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-recursive.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir /s /b demo`
  - Fixed operands: `/s /b demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-recursive.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Recurse`
  - Fixed operands: `-LiteralPath demo -Recurse`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `path/session` · Output: `object:FileSystemInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-recursive.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Recurse`
  - Fixed operands: `-LiteralPath demo -Recurse`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `path/session` · Output: `object:FileSystemInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### List details (m08.filesystem-navigation.list-details)

Inspect names and displayed metadata; Windows and POSIX columns are not interchangeable.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.list-details.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -l demo`
  - Fixed operands: `-l demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.list-details.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -l demo`
  - Fixed operands: `-l demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.list-details.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -l demo`
  - Fixed operands: `-l demo`
  - Dependencies: `ls` · `tool`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.list-details.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir demo`
  - Fixed operands: `demo`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.list-details.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Fixed operands: `-LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Dependencies: `Get-ChildItem`, `Select-Object` · `tool`
  - Input: `path/session` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.list-details.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Fixed operands: `-LiteralPath demo | Select-Object Name,Length,LastWriteTime`
  - Dependencies: `Get-ChildItem`, `Select-Object` · `tool`
  - Input: `path/session` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### Resolve absolute path (m08.filesystem-navigation.absolute-path)

Resolve a known existing directory to an absolute path; lexical and physical paths can differ.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.absolute-path.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(cd demo && pwd -P)`
  - Fixed operands: `demo && pwd -P)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.absolute-path.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(cd demo && pwd -P)`
  - Fixed operands: `demo && pwd -P)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.absolute-path.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(cd demo && pwd -P)`
  - Fixed operands: `demo && pwd -P)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.absolute-path.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for %I in (demo) do @echo %~fI`
  - Fixed operands: `%I in (demo) do @echo %~fI`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.absolute-path.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Resolve-Path -LiteralPath demo`
  - Fixed operands: `-LiteralPath demo`
  - Dependencies: `Resolve-Path` · `tool`
  - Input: `path/session` · Output: `object:PathInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.absolute-path.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Resolve-Path -LiteralPath demo`
  - Fixed operands: `-LiteralPath demo`
  - Dependencies: `Resolve-Path` · `tool`
  - Input: `path/session` · Output: `object:PathInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### Join path components (m08.filesystem-navigation.join-path)

Combine fixed directory and file components; a joined path is not proof of existence or confinement.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.join-path.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s/%s\n' demo note.txt`
  - Fixed operands: `'%s/%s\n' demo note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.join-path.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s/%s\n' demo note.txt`
  - Fixed operands: `'%s/%s\n' demo note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.join-path.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s/%s\n' demo note.txt`
  - Fixed operands: `'%s/%s\n' demo note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.join-path.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo\note.txt`
  - Fixed operands: `demo\note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.join-path.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Join-Path -Path demo -ChildPath note.txt`
  - Fixed operands: `-Path demo -ChildPath note.txt`
  - Dependencies: `Join-Path` · `tool`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.join-path.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Join-Path -Path demo -ChildPath note.txt`
  - Fixed operands: `-Path demo -ChildPath note.txt`
  - Dependencies: `Join-Path` · `tool`
  - Input: `path/session` · Output: `text:path`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### Check path existence (m08.filesystem-navigation.path-exists)

Check the existence of a known regular fixture path; existence is not an identity or type guarantee.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.filesystem-navigation.path-exists.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `test -e demo/note.txt`
  - Fixed operands: `-e demo/note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `status`
  - Outcome / error: Zero indicates condition holds; false predicate is an expected contrast.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.path-exists.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `test -e demo/note.txt`
  - Fixed operands: `-e demo/note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `status`
  - Outcome / error: Zero indicates condition holds; false predicate is an expected contrast.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.path-exists.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `test -e demo/note.txt`
  - Fixed operands: `-e demo/note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `status`
  - Outcome / error: Zero indicates condition holds; false predicate is an expected contrast.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.path-exists.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if exist "demo\note.txt" (echo EXISTS) else (echo ABSENT)`
  - Fixed operands: `exist "demo\note.txt" (echo EXISTS) else (echo ABSENT)`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.path-exists.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Test-Path -LiteralPath demo/note.txt`
  - Fixed operands: `-LiteralPath demo/note.txt`
  - Dependencies: `Test-Path` · `tool`
  - Input: `path/session` · Output: `object:Boolean`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.path-exists.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Test-Path -LiteralPath demo/note.txt`
  - Fixed operands: `-LiteralPath demo/note.txt`
  - Dependencies: `Test-Path` · `tool`
  - Input: `path/session` · Output: `object:Boolean`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

### Use directory stack (m08.filesystem-navigation.directory-stack)

Save and restore the working directory in the same disposable session; check both transitions.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable root with link-free demo/ and note.txt; isolated home; verify cwd and target.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.filesystem-navigation.directory-stack.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pushd demo && popd`
  - Fixed operands: `demo && popd`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-bash** · `m08.filesystem-navigation.directory-stack.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pushd demo && popd`
  - Fixed operands: `demo && popd`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **macos-zsh** · `m08.filesystem-navigation.directory-stack.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pushd demo && popd`
  - Fixed operands: `demo && popd`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-cmd** · `m08.filesystem-navigation.directory-stack.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pushd demo && popd`
  - Fixed operands: `demo && popd`
  - Dependencies: `builtin` · `shell`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-5.1** · `m08.filesystem-navigation.directory-stack.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Push-Location -LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Fixed operands: `-LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Dependencies: `Push-Location`, `Pop-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`
- **windows-powershell-7** · `m08.filesystem-navigation.directory-stack.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Push-Location -LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Fixed operands: `-LiteralPath demo -ErrorAction Stop; Pop-Location`
  - Dependencies: `Push-Location`, `Pop-Location` · `tool`
  - Input: `path/session` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.navigation` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../command-discovery/README.md) · [Next](../file-management/README.md)
