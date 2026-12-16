# Network diagnostics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare basic read-only local network diagnostics

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Basic network diagnostics](../../modules/m04/network-diagnostics/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Inspect local addresses (m08.network.local-addresses)

Inspect local interface addresses without external queries; do not publish real IP addresses.

Details: General local inventories are reference only in M08; live diagnostics follow the scoped M04 activity with fictional records. No external contact, no publication of real inventories, no native credit.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.network.local-addresses.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ip address show`
  - Fixed operands: `address show`
  - Dependencies: `ip` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.local-addresses.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ifconfig`
  - Fixed operands: `(none)`
  - Dependencies: `ifconfig` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.local-addresses.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ifconfig`
  - Fixed operands: `(none)`
  - Dependencies: `ifconfig` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.local-addresses.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ipconfig`
  - Fixed operands: `(none)`
  - Dependencies: `ipconfig.exe` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.local-addresses.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetIPAddress`
  - Fixed operands: `(none)`
  - Dependencies: `Get-NetIPAddress` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.local-addresses.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetIPAddress`
  - Fixed operands: `(none)`
  - Dependencies: `Get-NetIPAddress` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

### Inspect interface state (m08.network.interface-state)

Inspect local interface state only; no enable, disable or configuration changes.

Details: General local inventories are reference only in M08; live diagnostics follow the scoped M04 activity with fictional records. No external contact, no publication of real inventories, no native credit.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.network.interface-state.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ip link show`
  - Fixed operands: `link show`
  - Dependencies: `ip` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.interface-state.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ifconfig`
  - Fixed operands: `(none)`
  - Dependencies: `ifconfig` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.interface-state.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ifconfig`
  - Fixed operands: `(none)`
  - Dependencies: `ifconfig` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.interface-state.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `netsh interface show interface`
  - Fixed operands: `interface show interface`
  - Dependencies: `netsh.exe` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.interface-state.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetAdapter`
  - Fixed operands: `(none)`
  - Dependencies: `Get-NetAdapter` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.interface-state.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetAdapter`
  - Fixed operands: `(none)`
  - Dependencies: `Get-NetAdapter` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

### Inspect local routes (m08.network.local-routes)

Read local routing information without adding or removing routes; redact real topology.

Details: General local inventories are reference only in M08; live diagnostics follow the scoped M04 activity with fictional records. No external contact, no publication of real inventories, no native credit.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.network.local-routes.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ip route show`
  - Fixed operands: `route show`
  - Dependencies: `ip` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.local-routes.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `netstat -rn`
  - Fixed operands: `-rn`
  - Dependencies: `netstat` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.local-routes.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `netstat -rn`
  - Fixed operands: `-rn`
  - Dependencies: `netstat` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.local-routes.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `route print`
  - Fixed operands: `print`
  - Dependencies: `route.exe` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.local-routes.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetRoute`
  - Fixed operands: `(none)`
  - Dependencies: `Get-NetRoute` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.local-routes.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetRoute`
  - Fixed operands: `(none)`
  - Dependencies: `Get-NetRoute` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

### Inspect DNS configuration (m08.network.dns-config)

Inspect local resolver configuration only, without querying external DNS; actual configuration may be sensitive.

Details: General local inventories are reference only in M08; live diagnostics follow the scoped M04 activity with fictional records. No external contact, no publication of real inventories, no native credit.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.network.dns-config.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cat /etc/resolv.conf`
  - Fixed operands: `/etc/resolv.conf`
  - Dependencies: `cat` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.dns-config.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `scutil --dns`
  - Fixed operands: `--dns`
  - Dependencies: `scutil` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.dns-config.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `scutil --dns`
  - Fixed operands: `--dns`
  - Dependencies: `scutil` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.dns-config.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ipconfig /all`
  - Fixed operands: `/all`
  - Dependencies: `ipconfig.exe` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.dns-config.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-DnsClientServerAddress`
  - Fixed operands: `(none)`
  - Dependencies: `Get-DnsClientServerAddress` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.dns-config.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-DnsClientServerAddress`
  - Fixed operands: `(none)`
  - Dependencies: `Get-DnsClientServerAddress` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

### Resolve local name (m08.network.resolve-local-name)

Resolve only the fixture's localhost name if preflight guarantees local resolution; do not query arbitrary domains.

Details: Verify local resolution of localhost first; otherwise keep documentary.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.network.resolve-local-name.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `getent hosts localhost`
  - Fixed operands: `hosts localhost`
  - Dependencies: `getent` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.resolve-local-name.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dscacheutil -q host -a name localhost`
  - Fixed operands: `-q host -a name localhost`
  - Dependencies: `dscacheutil` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.resolve-local-name.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dscacheutil -q host -a name localhost`
  - Fixed operands: `-q host -a name localhost`
  - Dependencies: `dscacheutil` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.resolve-local-name.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.resolve-local-name.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Net.Dns]::GetHostAddresses('localhost')`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-network` · Output: `object:IPAddress`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.resolve-local-name.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `[Net.Dns]::GetHostAddresses('localhost')`
  - Fixed operands: `(none)`
  - Dependencies: `dotnet` · `tool`
  - Input: `local-network` · Output: `object:IPAddress`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

### Check loopback reachability (m08.network.loopback-reachability)

Send a single bounded probe to numeric IPv4 loopback only; ICMP policy can prevent a reply.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.network.loopback-reachability.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ping -c 1 -W 1 127.0.0.1`
  - Fixed operands: `-c 1 -W 1 127.0.0.1`
  - Dependencies: `ping` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.loopback-reachability.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ping -c 1 -W 1000 127.0.0.1`
  - Fixed operands: `-c 1 -W 1000 127.0.0.1`
  - Dependencies: `ping` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.loopback-reachability.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ping -c 1 -W 1000 127.0.0.1`
  - Fixed operands: `-c 1 -W 1000 127.0.0.1`
  - Dependencies: `ping` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.loopback-reachability.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ping -n 1 -w 1000 127.0.0.1`
  - Fixed operands: `-n 1 -w 1000 127.0.0.1`
  - Dependencies: `ping.exe` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.loopback-reachability.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Test-Connection -ComputerName 127.0.0.1 -Count 1`
  - Fixed operands: `-ComputerName 127.0.0.1 -Count 1`
  - Dependencies: `Test-Connection` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.loopback-reachability.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Test-Connection -TargetName 127.0.0.1 -Count 1`
  - Fixed operands: `-TargetName 127.0.0.1 -Count 1`
  - Dependencies: `Test-Connection` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

### List local listeners (m08.network.list-listeners)

Inspect local listening endpoints only; no scanning other machines, and redact actual addresses and process details.

Details: macOS text filter is not a structured exhaustive listener inventory.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: General local inventories are reference only in M08; live diagnostics follow the scoped M04 activity with fictional records. No external contact, no publication of real inventories, no native credit.

- **ubuntu-bash** · `m08.network.list-listeners.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ss -ltn`
  - Fixed operands: `-ltn`
  - Dependencies: `ss` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.list-listeners.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `netstat -an -p tcp | grep LISTEN`
  - Fixed operands: `-an -p tcp | grep LISTEN`
  - Dependencies: `netstat`, `grep` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.list-listeners.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `netstat -an -p tcp | grep LISTEN`
  - Fixed operands: `-an -p tcp | grep LISTEN`
  - Dependencies: `netstat`, `grep` · `tool`
  - Input: `local-network` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.list-listeners.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.list-listeners.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetTCPConnection -State Listen`
  - Fixed operands: `-State Listen`
  - Dependencies: `Get-NetTCPConnection` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.list-listeners.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-NetTCPConnection -State Listen`
  - Fixed operands: `-State Listen`
  - Dependencies: `Get-NetTCPConnection` · `tool`
  - Input: `local-network` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

### Check owned loopback port (m08.network.check-owned-port)

Observe the known loopback listener owned by the disposable harness; port number is fixed by the isolated fixture, not a target for scanning.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Local read-only diagnostics; numeric loopback only for active probe, outer timeout; no external DNS, scanning or configuration changes.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.network.check-owned-port.ubuntu-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-bash** · `m08.network.check-owned-port.macos-bash` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **macos-zsh** · `m08.network.check-owned-port.macos-zsh` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-cmd** · `m08.network.check-owned-port.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-5.1** · `m08.network.check-owned-port.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`
- **windows-powershell-7** · `m08.network.check-owned-port.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m04.network-diagnostics` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../system-resources/README.md) · [Next](../archive-integrity/README.md)
