# Processes and jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare process inspection and controlled job operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Process inspection](../../modules/m04/processes/README.md) · [Foreground and background jobs](../../modules/m04/jobs/README.md) · [Stopping disposable processes](../../modules/m04/stop-process/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### List processes (m08.process-job-control.list-processes)

Inspect the local process list read-only; redact host-specific names and IDs rather than publishing them.

Details: A general listing shows other visible processes; it is reference only. Live practice inspects only your own training shell or a finite owned child, as in M04; never publish real metadata or terminate from this list.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.process-job-control.list-processes.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ps -e -o pid,comm`
  - Fixed operands: `-e -o pid,comm`
  - Dependencies: `ps` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.list-processes.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ps -e -o pid,comm`
  - Fixed operands: `-e -o pid,comm`
  - Dependencies: `ps` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.list-processes.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ps -e -o pid,comm`
  - Fixed operands: `-e -o pid,comm`
  - Dependencies: `ps` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.list-processes.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tasklist`
  - Fixed operands: `(none)`
  - Dependencies: `tasklist.exe` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.list-processes.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Process | Select-Object Id,ProcessName`
  - Fixed operands: `| Select-Object Id,ProcessName`
  - Dependencies: `Get-Process`, `Select-Object` · `tool`
  - Input: `owned-process/job` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.list-processes.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Process | Select-Object Id,ProcessName`
  - Fixed operands: `| Select-Object Id,ProcessName`
  - Dependencies: `Get-Process`, `Select-Object` · `tool`
  - Input: `owned-process/job` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`

### Inspect selected process (m08.process-job-control.inspect-process)

Inspect only the known ID of the owned disposable child; revalidate identity because PIDs can be reused.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.process-job-control.inspect-process.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ps -p "$child_pid" -o pid,comm`
  - Fixed operands: `-p "$child_pid" -o pid,comm`
  - Dependencies: `ps` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.inspect-process.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ps -p "$child_pid" -o pid,comm`
  - Fixed operands: `-p "$child_pid" -o pid,comm`
  - Dependencies: `ps` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.inspect-process.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ps -p "$child_pid" -o pid,comm`
  - Fixed operands: `-p "$child_pid" -o pid,comm`
  - Dependencies: `ps` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.inspect-process.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tasklist /FI "PID eq %CHILD_PID%"`
  - Fixed operands: `/FI "PID eq %CHILD_PID%"`
  - Dependencies: `tasklist.exe` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.inspect-process.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Process -Id $childId`
  - Fixed operands: `-Id $childId`
  - Dependencies: `Get-Process` · `tool`
  - Input: `owned-process/job` · Output: `object:Process`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.inspect-process.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Process -Id $childId`
  - Fixed operands: `-Id $childId`
  - Dependencies: `Get-Process` · `tool`
  - Input: `owned-process/job` · Output: `object:Process`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`

### Start owned child (m08.process-job-control.start-child)

Run a known fixed script synchronously as a child with bounded lifetime and no real data; observe its exit separately.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Runs or controls a bounded owned child.

Safety: Use reviewed fixed fictional worker, retain identity/handle, bound runtime and output, confirm exit and cleanup. Never stop by arbitrary PID.

- **ubuntu-bash** · `m08.process-job-control.start-child.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash ./demo.sh`
  - Fixed operands: `./demo.sh`
  - Dependencies: `bash` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.start-child.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `bash ./demo.sh`
  - Fixed operands: `./demo.sh`
  - Dependencies: `bash` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.start-child.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `zsh ./demo.zsh`
  - Fixed operands: `./demo.zsh`
  - Dependencies: `zsh` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.start-child.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cmd.exe /d /c demo.cmd`
  - Fixed operands: `/d /c demo.cmd`
  - Dependencies: `cmd.exe` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.start-child.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `powershell.exe -NoProfile -File .\demo.ps1`
  - Fixed operands: `-NoProfile -File .\demo.ps1`
  - Dependencies: `powershell.exe` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.start-child.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `pwsh -NoProfile -File .\demo.ps1`
  - Fixed operands: `-NoProfile -File .\demo.ps1`
  - Dependencies: `pwsh` · `tool`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.processes` · `lookup-only`

### Start background job (m08.process-job-control.start-background)

Start the fixed short-lived worker in a disposable session, retaining the child or job identity for cleanup.

Details: The specific historical M04 PS5.1 job-B phase is illustrative only; no native proof here.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Runs or controls a bounded owned child.

Safety: Use reviewed fixed fictional worker, retain identity/handle, bound runtime and output, confirm exit and cleanup. Never stop by arbitrary PID.

- **ubuntu-bash** · `m08.process-job-control.start-background.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sleep 1 & child_pid=$!`
  - Fixed operands: `1 & child_pid=$!`
  - Dependencies: `sleep`, `builtin` · `tool`
  - Input: `owned-process/job` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.start-background.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sleep 1 & child_pid=$!`
  - Fixed operands: `1 & child_pid=$!`
  - Dependencies: `sleep`, `builtin` · `tool`
  - Input: `owned-process/job` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.start-background.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sleep 1 & child_pid=$!`
  - Fixed operands: `1 & child_pid=$!`
  - Dependencies: `sleep`, `builtin` · `tool`
  - Input: `owned-process/job` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.start-background.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.start-background.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$job = Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Fixed operands: `= Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Dependencies: `Start-Job`, `Start-Sleep` · `tool`
  - Input: `owned-process/job` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.start-background.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$job = Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Fixed operands: `= Start-Job -ScriptBlock { Start-Sleep -Seconds 1 }`
  - Dependencies: `Start-Job`, `Start-Sleep` · `tool`
  - Input: `owned-process/job` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`

### List shell jobs (m08.process-job-control.list-jobs)

Inspect shell-owned jobs in the current disposable session; OS processes and shell jobs are not interchangeable.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.process-job-control.list-jobs.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `jobs -l`
  - Fixed operands: `-l`
  - Dependencies: `builtin` · `shell`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.list-jobs.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `jobs -l`
  - Fixed operands: `-l`
  - Dependencies: `builtin` · `shell`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.list-jobs.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `jobs -l`
  - Fixed operands: `-l`
  - Dependencies: `builtin` · `shell`
  - Input: `owned-process/job` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.list-jobs.windows-cmd` · `unavailable`. No directly corresponding shell facility; different external workflows may exist.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.list-jobs.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Job`
  - Fixed operands: `(none)`
  - Dependencies: `Get-Job` · `tool`
  - Input: `owned-process/job` · Output: `object:Job`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.list-jobs.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Job`
  - Fixed operands: `(none)`
  - Dependencies: `Get-Job` · `tool`
  - Input: `owned-process/job` · Output: `object:Job`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`

### Wait for owned child (m08.process-job-control.wait-child)

Wait for the retained owned child or job and inspect its result; the fixture must terminate within a bounded time.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Runs or controls a bounded owned child.

Safety: Use reviewed fixed fictional worker, retain identity/handle, bound runtime and output, confirm exit and cleanup. Never stop by arbitrary PID.

- **ubuntu-bash** · `m08.process-job-control.wait-child.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wait "$child_pid"`
  - Fixed operands: `"$child_pid"`
  - Dependencies: `builtin` · `shell`
  - Input: `owned-process/job` · Output: `status`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.wait-child.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wait "$child_pid"`
  - Fixed operands: `"$child_pid"`
  - Dependencies: `builtin` · `shell`
  - Input: `owned-process/job` · Output: `status`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.wait-child.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wait "$child_pid"`
  - Fixed operands: `"$child_pid"`
  - Dependencies: `builtin` · `shell`
  - Input: `owned-process/job` · Output: `status`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.wait-child.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.wait-child.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Wait-Job -Job $job -Timeout 5`
  - Fixed operands: `-Job $job -Timeout 5`
  - Dependencies: `Wait-Job` · `tool`
  - Input: `owned-process/job` · Output: `object:Job`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.wait-child.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Wait-Job -Job $job -Timeout 5`
  - Fixed operands: `-Job $job -Timeout 5`
  - Dependencies: `Wait-Job` · `tool`
  - Input: `owned-process/job` · Output: `object:Job`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`

### Receive job output (m08.process-job-control.receive-job-output)

Read the output of the already identified completed job; stdout capture in POSIX or CMD requires an explicit transport, not a Receive-Job equivalent.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Reads and consumes the cached job output; use -Keep to retain it. Output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.process-job-control.receive-job-output.ubuntu-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.receive-job-output.macos-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.receive-job-output.macos-zsh` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.receive-job-output.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.receive-job-output.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Receive-Job -Job $job`
  - Fixed operands: `-Job $job`
  - Dependencies: `Receive-Job` · `tool`
  - Input: `owned-process/job` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.receive-job-output.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Receive-Job -Job $job`
  - Fixed operands: `-Job $job`
  - Dependencies: `Receive-Job` · `tool`
  - Input: `owned-process/job` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.processes` · `lookup-only`

### Stop owned child safely (m08.process-job-control.stop-owned-child)

Stop only an independently identified owned disposable worker using the retained handle and verified lifecycle; never terminate by an arbitrary PID.

Details: M04 retained-handle evidence is not proof of unguarded kill/taskkill/Stop-Process; use linked supervised workflow, no runnable snippet here.

Fixture: Owned short-lived worker and retained identity supplied by disposable harness; demo.sh/demo.zsh/demo.cmd/demo.ps1 emit fixed marker then exit.

Effect: Runs or controls a bounded owned child.

Safety: Use reviewed fixed fictional worker, retain identity/handle, bound runtime and output, confirm exit and cleanup. Never stop by arbitrary PID.

- **ubuntu-bash** · `m08.process-job-control.stop-owned-child.ubuntu-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-bash** · `m08.process-job-control.stop-owned-child.macos-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **macos-zsh** · `m08.process-job-control.stop-owned-child.macos-zsh` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-cmd** · `m08.process-job-control.stop-owned-child.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-5.1** · `m08.process-job-control.stop-owned-child.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`
- **windows-powershell-7** · `m08.process-job-control.stop-owned-child.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.processes` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../environment-config/README.md) · [Next](../permissions-identity/README.md)
