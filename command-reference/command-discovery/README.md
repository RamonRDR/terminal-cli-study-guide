# Help and command discovery

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare operations for locating commands and help

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Help and discovery](../../modules/m00/help-discovery/README.md) · [Developer tool discovery](../../modules/m06/tool-discovery/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Locate command (m08.command-discovery.locate-command)

Find the executable or command resolved by the shell; inspect the result before running it.

Details: Results are candidates, not proof of executable identity: CMD where.exe without a PATH qualifier also searches the current directory. For trusted application resolution use the narrower M06 lookup.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.locate-command.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `command -v printf`
  - Fixed operands: `-v printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.locate-command.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `command -v printf`
  - Fixed operands: `-v printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.locate-command.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `command -v printf`
  - Fixed operands: `-v printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.locate-command.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `where.exe cmd.exe`
  - Fixed operands: `cmd.exe`
  - Dependencies: `where.exe` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.locate-command.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command Get-Location`
  - Fixed operands: `Get-Location`
  - Dependencies: `Get-Command` · `tool`
  - Input: `command-name` · Output: `object:CommandInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.locate-command.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command Get-Location`
  - Fixed operands: `Get-Location`
  - Dependencies: `Get-Command` · `tool`
  - Input: `command-name` · Output: `object:CommandInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

### Identify command kind (m08.command-discovery.identify-command-kind)

Distinguish a builtin, alias, function or executable; do not infer equivalence from its name.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.identify-command-kind.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type printf`
  - Fixed operands: `printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.identify-command-kind.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type printf`
  - Fixed operands: `printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.identify-command-kind.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type printf`
  - Fixed operands: `printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.identify-command-kind.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.identify-command-kind.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command Get-Location | Select-Object CommandType`
  - Fixed operands: `Get-Location | Select-Object CommandType`
  - Dependencies: `Get-Command`, `Select-Object` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.identify-command-kind.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command Get-Location | Select-Object CommandType`
  - Fixed operands: `Get-Location | Select-Object CommandType`
  - Dependencies: `Get-Command`, `Select-Object` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

### List command candidates (m08.command-discovery.list-command-candidates)

Inspect multiple matches for a command; search order matters.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.list-command-candidates.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type -a printf`
  - Fixed operands: `-a printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.list-command-candidates.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type -a printf`
  - Fixed operands: `-a printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.list-command-candidates.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type -a printf`
  - Fixed operands: `-a printf`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.list-command-candidates.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `where.exe cmd.exe`
  - Fixed operands: `cmd.exe`
  - Dependencies: `where.exe` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.list-command-candidates.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command Get-Location -All`
  - Fixed operands: `Get-Location -All`
  - Dependencies: `Get-Command` · `tool`
  - Input: `command-name` · Output: `object:CommandInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.list-command-candidates.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Command Get-Location -All`
  - Fixed operands: `Get-Location -All`
  - Dependencies: `Get-Command` · `tool`
  - Input: `command-name` · Output: `object:CommandInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

### View usage (m08.command-discovery.view-usage)

Read a usage summary for a selected tool; options are tool-specific.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.view-usage.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls --help`
  - Fixed operands: `--help`
  - Dependencies: `ls` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.view-usage.macos-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.view-usage.macos-zsh` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.view-usage.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir /?`
  - Fixed operands: `/?`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.view-usage.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Help Get-Location`
  - Fixed operands: `Get-Location`
  - Dependencies: `Get-Help` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.view-usage.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Help Get-Location`
  - Fixed operands: `Get-Location`
  - Dependencies: `Get-Help` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

### Read detailed help (m08.command-discovery.read-help)

Read detailed local documentation; help may not be installed or up to date.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.read-help.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `man ls`
  - Fixed operands: `ls`
  - Dependencies: `man` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.read-help.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `man ls`
  - Fixed operands: `ls`
  - Dependencies: `man` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.read-help.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `man ls`
  - Fixed operands: `ls`
  - Dependencies: `man` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.read-help.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `help dir`
  - Fixed operands: `dir`
  - Dependencies: `help.exe` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.read-help.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Help Get-Location -Full`
  - Fixed operands: `Get-Location -Full`
  - Dependencies: `Get-Help` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.read-help.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Help Get-Location -Full`
  - Fixed operands: `Get-Location -Full`
  - Dependencies: `Get-Help` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

### Find help topic (m08.command-discovery.find-help-topic)

Search the local help index for a topic; absence of a match is not proof of absence of a command.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.find-help-topic.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `man -k printf`
  - Fixed operands: `-k printf`
  - Dependencies: `man` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.find-help-topic.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `man -k printf`
  - Fixed operands: `-k printf`
  - Dependencies: `man` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.find-help-topic.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `man -k printf`
  - Fixed operands: `-k printf`
  - Dependencies: `man` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.find-help-topic.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `help | findstr /I "copy"`
  - Fixed operands: `| findstr /I "copy"`
  - Dependencies: `help.exe`, `findstr.exe` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.find-help-topic.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Help *Location*`
  - Fixed operands: `*Location*`
  - Dependencies: `Get-Help` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.find-help-topic.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Help *Location*`
  - Fixed operands: `*Location*`
  - Dependencies: `Get-Help` · `tool`
  - Input: `command-name` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

### Inspect command version (m08.command-discovery.inspect-command-version)

Inspect the selected shell version or the Windows OS build reported by CMD; this is not the version of every external tool.

Details: CMD ver reports the Windows version/build, not an independent cmd.exe product version. Bash and Zsh probes refer to the resolved shell executable; PowerShell reports its runtime version.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.inspect-command-version.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash --version`
  - Fixed operands: `--version`
  - Dependencies: `bash` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.inspect-command-version.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash --version`
  - Fixed operands: `--version`
  - Dependencies: `bash` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.inspect-command-version.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `zsh --version`
  - Fixed operands: `--version`
  - Dependencies: `zsh` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.inspect-command-version.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ver`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.inspect-command-version.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$PSVersionTable.PSVersion`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `object:Version`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.inspect-command-version.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$PSVersionTable.PSVersion`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `object:Version`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

### Resolve alias (m08.command-discovery.resolve-alias)

Inspect the alias definition, not an assumed implementation; aliases may be absent.

Details: CMD doskey /macros lists every macro of the current console; run it only in a new isolated console holding only verified fictional macros. DOSKEY macros are console input substitutions, not POSIX aliases.

Fixture: Disposable local shell and known command names; help may be absent.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.command-discovery.resolve-alias.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `alias ll`
  - Fixed operands: `ll`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-bash** · `m08.command-discovery.resolve-alias.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `alias ll`
  - Fixed operands: `ll`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **macos-zsh** · `m08.command-discovery.resolve-alias.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `alias ll`
  - Fixed operands: `ll`
  - Dependencies: `builtin` · `shell`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-cmd** · `m08.command-discovery.resolve-alias.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `doskey /macros`
  - Fixed operands: `/macros`
  - Dependencies: `doskey.exe` · `tool`
  - Input: `command-name` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-5.1** · `m08.command-discovery.resolve-alias.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Alias dir`
  - Fixed operands: `dir`
  - Dependencies: `Get-Alias` · `tool`
  - Input: `command-name` · Output: `object:AliasInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`
- **windows-powershell-7** · `m08.command-discovery.resolve-alias.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Alias dir`
  - Fixed operands: `dir`
  - Dependencies: `Get-Alias` · `tool`
  - Input: `command-name` · Output: `object:AliasInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m00.help-discovery` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Next](../filesystem-navigation/README.md)
