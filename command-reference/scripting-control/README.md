# Scripting and control flow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare shell control-flow and automation operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Arguments and input](../../modules/m05/script-arguments/README.md) · [Conditionals](../../modules/m05/conditions/README.md) · [Loops and iteration](../../modules/m05/loops/README.md) · [Functions and reuse](../../modules/m05/functions/README.md) · [Error handling](../../modules/m05/error-handling/README.md) · [Idempotency and dry runs](../../modules/m05/idempotency/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Run fixed script (m08.scripting-control.run-fixed-script)

Invoke a known script in its appropriate shell using the disposable workspace; no untrusted downloaded script or policy bypass.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Runs or controls a bounded owned child.

Safety: Use reviewed fixed fictional worker, retain identity/handle, bound runtime and output, confirm exit and cleanup. Never stop by arbitrary PID.

- **ubuntu-bash** · `m08.scripting-control.run-fixed-script.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash ./demo.sh`
  - Fixed operands: `./demo.sh`
  - Dependencies: `bash` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.run-fixed-script.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash ./demo.sh`
  - Fixed operands: `./demo.sh`
  - Dependencies: `bash` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.run-fixed-script.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `zsh ./demo.zsh`
  - Fixed operands: `./demo.zsh`
  - Dependencies: `zsh` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.run-fixed-script.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cmd.exe /d /c demo.cmd`
  - Fixed operands: `/d /c demo.cmd`
  - Dependencies: `cmd.exe` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.run-fixed-script.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `powershell.exe -NoProfile -File .\demo.ps1`
  - Fixed operands: `-NoProfile -File .\demo.ps1`
  - Dependencies: `powershell.exe` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.run-fixed-script.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwsh -NoProfile -File .\demo.ps1`
  - Fixed operands: `-NoProfile -File .\demo.ps1`
  - Dependencies: `pwsh` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

### Read arguments (m08.scripting-control.read-arguments)

Read the first argument in a fixed script invoked with demo; shell positional and array conventions differ.

Details: Inside a script invoked with demo, not an interactive CMD prompt.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.scripting-control.read-arguments.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$1"`
  - Fixed operands: `'%s\n' "$1"`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.read-arguments.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$1"`
  - Fixed operands: `'%s\n' "$1"`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.read-arguments.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$1"`
  - Fixed operands: `'%s\n' "$1"`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.read-arguments.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo %~1`
  - Fixed operands: `%~1`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.read-arguments.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$args[0]`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.read-arguments.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$args[0]`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

### Inspect exit status (m08.scripting-control.inspect-exit-status)

Inspect the immediately preceding fixed native command status; PowerShell native exit code is not the same as success of a cmdlet.

Details: CMD %ERRORLEVEL% shows the dynamic exit code only with command extensions enabled and no environment variable named ERRORLEVEL; clear it with set "ERRORLEVEL=" before the observed command. PowerShell LASTEXITCODE is the program-defined exit code of the immediately preceding native command; for cmdlets inspect $? and error records instead.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.scripting-control.inspect-exit-status.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$?"`
  - Fixed operands: `'%s\n' "$?"`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.inspect-exit-status.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$?"`
  - Fixed operands: `'%s\n' "$?"`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.inspect-exit-status.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' "$?"`
  - Fixed operands: `'%s\n' "$?"`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.inspect-exit-status.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo %ERRORLEVEL%`
  - Fixed operands: `%ERRORLEVEL%`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text:number`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.inspect-exit-status.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$LASTEXITCODE`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:Int32`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.inspect-exit-status.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$LASTEXITCODE`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:Int32`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

### Conditional branch (m08.scripting-control.conditional-branch)

Branch on an explicit known file predicate; distinguish missing from a failed read in real workflows.

Details: CMD IF EXIST includes directories; this fixture excludes them.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.scripting-control.conditional-branch.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Fixed operands: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.conditional-branch.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Fixed operands: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.conditional-branch.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Fixed operands: `test -f note.txt; then echo READY; else echo ABSENT; fi`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.conditional-branch.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if exist note.txt (echo READY) else (echo ABSENT)`
  - Fixed operands: `exist note.txt (echo READY) else (echo ABSENT)`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.conditional-branch.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if (Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Fixed operands: `(Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Dependencies: `Test-Path` · `tool`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.conditional-branch.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if (Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Fixed operands: `(Test-Path -LiteralPath note.txt -PathType Leaf) { 'READY' } else { 'ABSENT' }`
  - Dependencies: `Test-Path` · `tool`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

### Iterate values (m08.scripting-control.iterate-values)

Iterate two fixed fictional values in order; CMD interactive FOR uses one percent sign and batch uses two.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Prints the fixed values; POSIX and PowerShell assign the loop variable x in the current disposable shell or script scope. No file changes.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.scripting-control.iterate-values.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Fixed operands: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.iterate-values.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Fixed operands: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.iterate-values.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for x in alpha beta; do printf '%s\n' "$x"; done`
  - Fixed operands: `x in alpha beta; do printf '%s\n' "$x"; done`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.iterate-values.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for %X in (alpha beta) do @echo %X`
  - Fixed operands: `%X in (alpha beta) do @echo %X`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.iterate-values.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `foreach ($x in 'alpha','beta') { $x }`
  - Fixed operands: `($x in 'alpha','beta') { $x }`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.iterate-values.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `foreach ($x in 'alpha','beta') { $x }`
  - Fixed operands: `($x in 'alpha','beta') { $x }`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

### Define reusable function or routine (m08.scripting-control.define-function)

Define and invoke a fixed reusable shell routine with no external side effects; CMD labels are script subroutines, not shell functions.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Changes only the disposable shell session.

Safety: Use a separate disposable shell with isolated home and environment. Verify targets, then close the session.

- **ubuntu-bash** · `m08.scripting-control.define-function.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `report() { printf '%s\n' demo; }; report`
  - Fixed operands: `{ printf '%s\n' demo; }; report`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.define-function.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `report() { printf '%s\n' demo; }; report`
  - Fixed operands: `{ printf '%s\n' demo; }; report`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.define-function.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `report() { printf '%s\n' demo; }; report`
  - Fixed operands: `{ printf '%s\n' demo; }; report`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.define-function.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.define-function.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `function Write-Demo { 'demo' }; Write-Demo`
  - Fixed operands: `Write-Demo { 'demo' }; Write-Demo`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.define-function.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `function Write-Demo { 'demo' }; Write-Demo`
  - Fixed operands: `Write-Demo { 'demo' }; Write-Demo`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

### Handle failure (m08.scripting-control.handle-failure)

Handle a controlled child exit or terminating error explicitly; do not suppress unexpected failures.

Details: Branch-only illustration: the FAILED marker shows a handled outcome, not the original exit status. To propagate failure, capture the exact status immediately and exit with it, checked by an independent oracle.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.scripting-control.handle-failure.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Fixed operands: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.handle-failure.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Fixed operands: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.handle-failure.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `if (exit 7); then echo OK; else echo FAILED; fi`
  - Fixed operands: `(exit 7); then echo OK; else echo FAILED; fi`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.handle-failure.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cmd.exe /d /c exit 7 || echo FAILED`
  - Fixed operands: `/d /c exit 7 || echo FAILED`
  - Dependencies: `cmd.exe`, `builtin` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.handle-failure.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `try { throw 'demo-error' } catch { 'FAILED' }`
  - Fixed operands: `{ throw 'demo-error' } catch { 'FAILED' }`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.handle-failure.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `try { throw 'demo-error' } catch { 'FAILED' }`
  - Fixed operands: `{ throw 'demo-error' } catch { 'FAILED' }`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

### Guard dry-run and apply (m08.scripting-control.dry-run-guard)

Display the planned action without writing; applying it needs a separately guarded path, not a blind command replacement.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Reviewed fixed demo scripts, fictional argument demo and owned note.txt; CMD FOR examples interactive except positional arguments inside batch.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.scripting-control.dry-run-guard.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' 'Would create fresh.txt'`
  - Fixed operands: `'%s\n' 'Would create fresh.txt'`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-bash** · `m08.scripting-control.dry-run-guard.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' 'Would create fresh.txt'`
  - Fixed operands: `'%s\n' 'Would create fresh.txt'`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **macos-zsh** · `m08.scripting-control.dry-run-guard.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' 'Would create fresh.txt'`
  - Fixed operands: `'%s\n' 'Would create fresh.txt'`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-cmd** · `m08.scripting-control.dry-run-guard.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo Would create fresh.txt`
  - Fixed operands: `Would create fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-5.1** · `m08.scripting-control.dry-run-guard.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `New-Item -ItemType File -Path fresh.txt -WhatIf`
  - Fixed operands: `-ItemType File -Path fresh.txt -WhatIf`
  - Dependencies: `New-Item` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`
- **windows-powershell-7** · `m08.scripting-control.dry-run-guard.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `New-Item -ItemType File -Path fresh.txt -WhatIf`
  - Fixed operands: `-ItemType File -Path fresh.txt -WhatIf`
  - Dependencies: `New-Item` · `tool`
  - Input: `script/session` · Output: `text`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m05.script-arguments` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../archive-integrity/README.md) · [Next](../developer-workflows/README.md)
