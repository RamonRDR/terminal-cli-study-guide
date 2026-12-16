# Environment and configuration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare environment and configuration operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Environment variables](../../modules/m03/environment/README.md) · [PATH and resolution](../../modules/m03/path-variable/README.md) · [Profiles and startup](../../modules/m03/profiles/README.md) · [History and privacy](../../modules/m03/shell-history/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Read environment variable (m08.environment-config.read-env)

Read only the fictional CLI_DEMO variable in a disposable child; distinguish missing and empty values.

Details: CMD set CLI_DEMO is a prefix query, not an exact-name check: first verify that only the fictional CLI_ variables exist in the isolated child. CMD cannot hold an empty variable, so missing and empty are not distinguishable there.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.environment-config.read-env.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printenv CLI_DEMO`
  - Fixed operands: `CLI_DEMO`
  - Dependencies: `printenv` · `tool`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.read-env.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printenv CLI_DEMO`
  - Fixed operands: `CLI_DEMO`
  - Dependencies: `printenv` · `tool`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.read-env.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printenv CLI_DEMO`
  - Fixed operands: `CLI_DEMO`
  - Dependencies: `printenv` · `tool`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.read-env.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `set CLI_DEMO`
  - Fixed operands: `CLI_DEMO`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.read-env.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:CLI_DEMO`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.read-env.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:CLI_DEMO`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

### Set session environment (m08.environment-config.set-session-env)

Set CLI_DEMO for the disposable process and its children, never a persistent user or machine value.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.environment-config.set-session-env.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `export CLI_DEMO=demo`
  - Fixed operands: `CLI_DEMO=demo`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.set-session-env.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `export CLI_DEMO=demo`
  - Fixed operands: `CLI_DEMO=demo`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.set-session-env.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `export CLI_DEMO=demo`
  - Fixed operands: `CLI_DEMO=demo`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.set-session-env.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `set "CLI_DEMO=demo"`
  - Fixed operands: `"CLI_DEMO=demo"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.set-session-env.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:CLI_DEMO = 'demo'`
  - Fixed operands: `= 'demo'`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.set-session-env.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:CLI_DEMO = 'demo'`
  - Fixed operands: `= 'demo'`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

### Unset session variable (m08.environment-config.unset-session-env)

Remove only the fictional variable from the disposable session; verify missing afterward.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.environment-config.unset-session-env.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `unset CLI_DEMO`
  - Fixed operands: `CLI_DEMO`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.unset-session-env.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `unset CLI_DEMO`
  - Fixed operands: `CLI_DEMO`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.unset-session-env.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `unset CLI_DEMO`
  - Fixed operands: `CLI_DEMO`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.unset-session-env.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `set "CLI_DEMO="`
  - Fixed operands: `"CLI_DEMO="`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.unset-session-env.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Remove-Item -LiteralPath Env:CLI_DEMO`
  - Fixed operands: `-LiteralPath Env:CLI_DEMO`
  - Dependencies: `Remove-Item` · `tool`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.unset-session-env.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Remove-Item -LiteralPath Env:CLI_DEMO`
  - Fixed operands: `-LiteralPath Env:CLI_DEMO`
  - Dependencies: `Remove-Item` · `tool`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

### List environment variables safely (m08.environment-config.list-env)

List only known fictional environment values; do not dump an actual environment containing secrets.

Details: CMD set CLI_ lists every variable whose name starts with CLI_; run it only after verifying that the isolated child holds only the fictional CLI_DEMO and CLI_MODE.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.environment-config.list-env.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printenv CLI_DEMO CLI_MODE`
  - Fixed operands: `CLI_DEMO CLI_MODE`
  - Dependencies: `printenv` · `tool`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.list-env.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printenv CLI_DEMO CLI_MODE`
  - Fixed operands: `CLI_DEMO CLI_MODE`
  - Dependencies: `printenv` · `tool`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.list-env.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printenv CLI_DEMO CLI_MODE`
  - Fixed operands: `CLI_DEMO CLI_MODE`
  - Dependencies: `printenv` · `tool`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.list-env.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `set CLI_`
  - Fixed operands: `CLI_`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.list-env.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem Env:CLI_DEMO,Env:CLI_MODE`
  - Fixed operands: `Env:CLI_DEMO,Env:CLI_MODE`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `session-environment` · Output: `object:DictionaryEntry`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.list-env.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem Env:CLI_DEMO,Env:CLI_MODE`
  - Fixed operands: `Env:CLI_DEMO,Env:CLI_MODE`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `session-environment` · Output: `object:DictionaryEntry`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

### Inspect PATH (m08.environment-config.inspect-path)

Inspect PATH locally without publishing real paths; delimiters differ between POSIX and Windows.

Details: CMD echo %PATH% needs a defined value without special characters; if PATH is undefined or empty, echo reports the echo mode instead of a value.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.environment-config.inspect-path.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$PATH"`
  - Fixed operands: `'%s\n' "$PATH"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-path.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$PATH"`
  - Fixed operands: `'%s\n' "$PATH"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-path.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$PATH"`
  - Fixed operands: `'%s\n' "$PATH"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-path.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo %PATH%`
  - Fixed operands: `%PATH%`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-path.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:PATH -split ';'`
  - Fixed operands: `-split ';'`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-path.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:PATH -split ';'`
  - Fixed operands: `-split ';'`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

### Prepend isolated child PATH (m08.environment-config.prepend-child-path)

Prepend the verified absolute path of an empty trusted fixture tools directory only in a disposable child; never add the current directory or unknown executables.

Details: Verify first that the inherited PATH is nonempty and has no empty or relative entries; an empty PATH leaves a trailing empty component that searches the current directory.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.environment-config.prepend-child-path.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `export PATH="$PWD/tools:$PATH"`
  - Fixed operands: `PATH="$PWD/tools:$PATH"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.prepend-child-path.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `export PATH="$PWD/tools:$PATH"`
  - Fixed operands: `PATH="$PWD/tools:$PATH"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.prepend-child-path.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `export PATH="$PWD/tools:$PATH"`
  - Fixed operands: `PATH="$PWD/tools:$PATH"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.prepend-child-path.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `set "PATH=%CD%\tools;%PATH%"`
  - Fixed operands: `"PATH=%CD%\tools;%PATH%"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.prepend-child-path.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:PATH = (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Fixed operands: `= (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Dependencies: `Join-Path` · `tool`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.prepend-child-path.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:PATH = (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Fixed operands: `= (Join-Path $PWD.Path 'tools') + ';' + $env:PATH`
  - Dependencies: `Join-Path` · `tool`
  - Input: `session-environment` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

### Inspect profile location (m08.environment-config.inspect-profile)

Inspect only the expected isolated profile path; do not execute or edit a real startup file.

Details: Expected example paths only, not proof of which startup file loaded.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.environment-config.inspect-profile.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$HOME/.bashrc"`
  - Fixed operands: `'%s\n' "$HOME/.bashrc"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-profile.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$HOME/.bashrc"`
  - Fixed operands: `'%s\n' "$HOME/.bashrc"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-profile.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$HOME/.zshrc"`
  - Fixed operands: `'%s\n' "$HOME/.zshrc"`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-profile.windows-cmd` · `unavailable`. No directly corresponding shell facility; different external workflows may exist.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-profile.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$PROFILE`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-profile.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$PROFILE`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

### Inspect fictional session history (m08.environment-config.inspect-history)

Inspect a deliberately isolated session containing only fictional commands; no persistent history edits or real history disclosure.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Isolated child with fictional CLI_DEMO=demo and CLI_MODE=test; empty trusted tools directory, no real profiles/history.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.environment-config.inspect-history.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `history`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-bash** · `m08.environment-config.inspect-history.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `history`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **macos-zsh** · `m08.environment-config.inspect-history.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `history`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-cmd** · `m08.environment-config.inspect-history.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `doskey /history`
  - Fixed operands: `/history`
  - Dependencies: `doskey.exe` · `tool`
  - Input: `session-environment` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-5.1** · `m08.environment-config.inspect-history.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-History`
  - Fixed operands: `(none)`
  - Dependencies: `Get-History` · `tool`
  - Input: `session-environment` · Output: `object:HistoryInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`
- **windows-powershell-7** · `m08.environment-config.inspect-history.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-History`
  - Fixed operands: `(none)`
  - Dependencies: `Get-History` · `tool`
  - Input: `session-environment` · Output: `object:HistoryInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m03.environment` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../streams-pipelines/README.md) · [Next](../process-job-control/README.md)
