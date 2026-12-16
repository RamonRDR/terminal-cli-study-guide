# System and resources

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare system and resource inspection operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [System and resource information](../../modules/m04/system-info/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Inspect OS version (m08.system-resources.os-version)

Read local operating-system release information; kernel and distribution versions are distinct.

Details: Windows PowerShell 5.1 reads OSVersion through legacy .NET Framework, which can report a compatibility version; it is runtime-reported metadata, not an independent OS oracle.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.os-version.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cat /etc/os-release`
  - Fixed operands: `/etc/os-release`
  - Dependencies: `cat` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.os-version.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sw_vers`
  - Fixed operands: `(none)`
  - Dependencies: `sw_vers` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.os-version.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sw_vers`
  - Fixed operands: `(none)`
  - Dependencies: `sw_vers` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.os-version.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ver`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.os-version.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::OSVersion.Version`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:Version`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.os-version.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::OSVersion.Version`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:Version`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

### Inspect kernel version (m08.system-resources.kernel-version)

Inspect the reported kernel or OS build; do not equate Windows version metadata with a POSIX kernel release.

Details: Windows PowerShell 5.1 reads OSVersion through legacy .NET Framework, which can report a compatibility version; treat it as runtime-reported metadata.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.kernel-version.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uname -r`
  - Fixed operands: `-r`
  - Dependencies: `uname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.kernel-version.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uname -r`
  - Fixed operands: `-r`
  - Dependencies: `uname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.kernel-version.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uname -r`
  - Fixed operands: `-r`
  - Dependencies: `uname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.kernel-version.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ver`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.kernel-version.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::OSVersion.Version`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:Version`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.kernel-version.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::OSVersion.Version`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:Version`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

### Inspect architecture (m08.system-resources.architecture)

Inspect the architecture reported by the selected environment; machine, OS and process architecture can differ under emulation or compatibility layers.

Details: The Windows PROCESSOR_ARCHITECTURE environment value is process-environment metadata, not independent proof of the native host architecture. See M04 for the separate guarded native host oracle.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.architecture.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uname -m`
  - Fixed operands: `-m`
  - Dependencies: `uname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.architecture.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uname -m`
  - Fixed operands: `-m`
  - Dependencies: `uname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.architecture.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uname -m`
  - Fixed operands: `-m`
  - Dependencies: `uname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.architecture.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo %PROCESSOR_ARCHITECTURE%`
  - Fixed operands: `%PROCESSOR_ARCHITECTURE%`
  - Dependencies: `builtin` · `shell`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.architecture.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:PROCESSOR_ARCHITECTURE`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `local-system` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.architecture.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `$env:PROCESSOR_ARCHITECTURE`
  - Fixed operands: `(none)`
  - Dependencies: `builtin` · `shell`
  - Input: `local-system` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

### Inspect host name (m08.system-resources.hostname)

Read the local host name without sending a network request; treat real host identifiers as private.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.hostname.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `hostname`
  - Fixed operands: `(none)`
  - Dependencies: `hostname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.hostname.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `hostname`
  - Fixed operands: `(none)`
  - Dependencies: `hostname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.hostname.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `hostname`
  - Fixed operands: `(none)`
  - Dependencies: `hostname` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.hostname.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `hostname`
  - Fixed operands: `(none)`
  - Dependencies: `hostname.exe` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.hostname.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::MachineName`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.hostname.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::MachineName`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

### Inspect CPU information (m08.system-resources.cpu-info)

Inspect local CPU information; logical processor count is not necessarily physical core count.

Details: The count is the logical processors visible to this process; it can vary with OS version, processor groups, affinity and inherited environment values such as NUMBER_OF_PROCESSORS.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.cpu-info.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `getconf _NPROCESSORS_ONLN`
  - Fixed operands: `_NPROCESSORS_ONLN`
  - Dependencies: `getconf` · `tool`
  - Input: `local-system` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.cpu-info.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sysctl -n hw.logicalcpu`
  - Fixed operands: `-n hw.logicalcpu`
  - Dependencies: `sysctl` · `tool`
  - Input: `local-system` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.cpu-info.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sysctl -n hw.logicalcpu`
  - Fixed operands: `-n hw.logicalcpu`
  - Dependencies: `sysctl` · `tool`
  - Input: `local-system` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.cpu-info.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo %NUMBER_OF_PROCESSORS%`
  - Fixed operands: `%NUMBER_OF_PROCESSORS%`
  - Dependencies: `builtin` · `shell`
  - Input: `local-system` · Output: `text:number`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.cpu-info.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::ProcessorCount`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:Int32`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.cpu-info.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Environment]::ProcessorCount`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-system` · Output: `object:Int32`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

### Inspect memory information (m08.system-resources.memory-info)

Inspect available local memory information; free, available and total are not interchangeable.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.memory-info.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `free -b`
  - Fixed operands: `-b`
  - Dependencies: `free` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.memory-info.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sysctl -n hw.memsize`
  - Fixed operands: `-n hw.memsize`
  - Dependencies: `sysctl` · `tool`
  - Input: `local-system` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.memory-info.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sysctl -n hw.memsize`
  - Fixed operands: `-n hw.memsize`
  - Dependencies: `sysctl` · `tool`
  - Input: `local-system` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.memory-info.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.memory-info.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Fixed operands: `Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Dependencies: `Get-CimInstance`, `Select-Object` · `tool`
  - Input: `local-system` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.memory-info.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Fixed operands: `Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory`
  - Dependencies: `Get-CimInstance`, `Select-Object` · `tool`
  - Input: `local-system` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

### Inspect disk free space (m08.system-resources.disk-space)

Inspect free space for the current disposable workspace volume; units and provider properties differ.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.disk-space.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `df -k .`
  - Fixed operands: `-k .`
  - Dependencies: `df` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.disk-space.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `df -k .`
  - Fixed operands: `-k .`
  - Dependencies: `df` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.disk-space.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `df -k .`
  - Fixed operands: `-k .`
  - Dependencies: `df` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.disk-space.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir .`
  - Fixed operands: `.`
  - Dependencies: `builtin` · `shell`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.disk-space.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-PSDrive -Name $PWD.Drive.Name`
  - Fixed operands: `-Name $PWD.Drive.Name`
  - Dependencies: `Get-PSDrive` · `tool`
  - Input: `local-system` · Output: `object:PSDriveInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.disk-space.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-PSDrive -Name $PWD.Drive.Name`
  - Fixed operands: `-Name $PWD.Drive.Name`
  - Dependencies: `Get-PSDrive` · `tool`
  - Input: `local-system` · Output: `object:PSDriveInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

### Inspect uptime (m08.system-resources.uptime)

Inspect local system uptime or boot time; these are related measurements, not identical output fields.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local host information; inspect disposable workspace volume, redact real details.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.system-resources.uptime.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uptime`
  - Fixed operands: `(none)`
  - Dependencies: `uptime` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-bash** · `m08.system-resources.uptime.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uptime`
  - Fixed operands: `(none)`
  - Dependencies: `uptime` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **macos-zsh** · `m08.system-resources.uptime.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `uptime`
  - Fixed operands: `(none)`
  - Dependencies: `uptime` · `tool`
  - Input: `local-system` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-cmd** · `m08.system-resources.uptime.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-5.1** · `m08.system-resources.uptime.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-CimInstance Win32_OperatingSystem).LastBootUpTime`
  - Fixed operands: `Win32_OperatingSystem).LastBootUpTime`
  - Dependencies: `Get-CimInstance` · `tool`
  - Input: `local-system` · Output: `object:DateTime`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`
- **windows-powershell-7** · `m08.system-resources.uptime.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-CimInstance Win32_OperatingSystem).LastBootUpTime`
  - Fixed operands: `Win32_OperatingSystem).LastBootUpTime`
  - Dependencies: `Get-CimInstance` · `tool`
  - Input: `local-system` · Output: `object:DateTime`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.system-info` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../permissions-identity/README.md) · [Next](../network/README.md)
