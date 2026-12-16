# Permissions and identity

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare read-only identity and access inspection operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Permissions and access](../../modules/m04/permissions/README.md) · [Identity and least privilege](../../modules/m04/identity/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Inspect current user (m08.permissions-identity.current-user)

Inspect the current identity locally; redact real names and domains before sharing output.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.current-user.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami`
  - Fixed operands: `(none)`
  - Dependencies: `whoami` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.current-user.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami`
  - Fixed operands: `(none)`
  - Dependencies: `whoami` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.current-user.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami`
  - Fixed operands: `(none)`
  - Dependencies: `whoami` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.current-user.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami`
  - Fixed operands: `(none)`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.current-user.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe`
  - Fixed operands: `(none)`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.current-user.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe`
  - Fixed operands: `(none)`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

### Inspect user identifier (m08.permissions-identity.user-id)

Inspect the POSIX effective numeric user ID or the Windows user security identifier; the formats and identity models differ.

Details: POSIX id -u reports the effective UID by default; Windows whoami user output describes the token user SID, not a numeric POSIX UID.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.user-id.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id -u`
  - Fixed operands: `-u`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.user-id.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id -u`
  - Fixed operands: `-u`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.user-id.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id -u`
  - Fixed operands: `-u`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.user-id.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami /user`
  - Fixed operands: `/user`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.user-id.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe /user`
  - Fixed operands: `/user`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.user-id.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe /user`
  - Fixed operands: `/user`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

### Inspect group memberships (m08.permissions-identity.group-memberships)

Inspect local group memberships; group listings are not a complete effective-access decision.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.group-memberships.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id -Gn`
  - Fixed operands: `-Gn`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.group-memberships.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id -Gn`
  - Fixed operands: `-Gn`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.group-memberships.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id -Gn`
  - Fixed operands: `-Gn`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.group-memberships.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami /groups`
  - Fixed operands: `/groups`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.group-memberships.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe /groups`
  - Fixed operands: `/groups`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.group-memberships.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe /groups`
  - Fixed operands: `/groups`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

### Inspect effective identity (m08.permissions-identity.effective-identity)

Inspect effective identity and token attributes without assuming POSIX effective UID equals a Windows access token.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.effective-identity.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id`
  - Fixed operands: `(none)`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.effective-identity.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id`
  - Fixed operands: `(none)`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.effective-identity.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `id`
  - Fixed operands: `(none)`
  - Dependencies: `id` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.effective-identity.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami /all`
  - Fixed operands: `/all`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.effective-identity.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe /all`
  - Fixed operands: `/all`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.effective-identity.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `whoami.exe /all`
  - Fixed operands: `/all`
  - Dependencies: `whoami.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate LASTEXITCODE for native executable; text output is not a PowerShell error record.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

### Inspect permission mode (m08.permissions-identity.inspect-mode)

Inspect permission bits or displayed Windows file attributes for a known fixture; Windows attributes are not POSIX mode bits.

Details: Windows alternatives show attributes rather than POSIX mode bits; inspect ACL separately.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.inspect-mode.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -c '%a' note.txt`
  - Fixed operands: `-c '%a' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-mode.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%Lp' note.txt`
  - Fixed operands: `-f '%Lp' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-mode.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%Lp' note.txt`
  - Fixed operands: `-f '%Lp' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-mode.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `attrib note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `attrib.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-mode.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath note.txt).Attributes`
  - Fixed operands: `-LiteralPath note.txt).Attributes`
  - Dependencies: `Get-Item` · `tool`
  - Input: `local-identity/fixture` · Output: `object:FileAttributes`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-mode.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath note.txt).Attributes`
  - Fixed operands: `-LiteralPath note.txt).Attributes`
  - Dependencies: `Get-Item` · `tool`
  - Input: `local-identity/fixture` · Output: `object:FileAttributes`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

### Inspect owner (m08.permissions-identity.inspect-owner)

Inspect the owner of the fictional note.txt; ownership is distinct from full effective permissions.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.inspect-owner.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -c '%U' note.txt`
  - Fixed operands: `-c '%U' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-owner.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%Su' note.txt`
  - Fixed operands: `-f '%Su' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-owner.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%Su' note.txt`
  - Fixed operands: `-f '%Su' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-owner.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir /q note.txt`
  - Fixed operands: `/q note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-owner.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Acl -LiteralPath note.txt).Owner`
  - Fixed operands: `-LiteralPath note.txt).Owner`
  - Dependencies: `Get-Acl` · `tool`
  - Input: `local-identity/fixture` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-owner.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Acl -LiteralPath note.txt).Owner`
  - Fixed operands: `-LiteralPath note.txt).Owner`
  - Dependencies: `Get-Acl` · `tool`
  - Input: `local-identity/fixture` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

### Inspect ACL (m08.permissions-identity.inspect-acl)

Read ACL information for the fixture only; ACL tools and filesystem support vary, and listing is not access simulation.

Details: getfacl is optional; do not install it just for this example.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.inspect-acl.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `getfacl note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `getfacl` · `optional` · Optional; no installation required
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-acl.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -le note.txt`
  - Fixed operands: `-le note.txt`
  - Dependencies: `ls` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-acl.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `ls -le note.txt`
  - Fixed operands: `-le note.txt`
  - Dependencies: `ls` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-acl.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `icacls note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `icacls.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-acl.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Acl -LiteralPath note.txt`
  - Fixed operands: `-LiteralPath note.txt`
  - Dependencies: `Get-Acl` · `tool`
  - Input: `local-identity/fixture` · Output: `object:FileSecurity`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-acl.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Acl -LiteralPath note.txt`
  - Fixed operands: `-LiteralPath note.txt`
  - Dependencies: `Get-Acl` · `tool`
  - Input: `local-identity/fixture` · Output: `object:FileSecurity`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

### Inspect effective access constraints (m08.permissions-identity.inspect-access)

Inspect a read-access predicate or displayed ACL constraints for the known file; no write probe and no guarantee of subsequent access.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Read-only local identity or regular owned note.txt; never change ACL, mode or owner; redact actual identities.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.permissions-identity.inspect-access.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `test -r note.txt`
  - Fixed operands: `-r note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `local-identity/fixture` · Output: `status`
  - Outcome / error: Zero indicates condition holds; false predicate is an expected contrast.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-bash** · `m08.permissions-identity.inspect-access.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `test -r note.txt`
  - Fixed operands: `-r note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `local-identity/fixture` · Output: `status`
  - Outcome / error: Zero indicates condition holds; false predicate is an expected contrast.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **macos-zsh** · `m08.permissions-identity.inspect-access.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `test -r note.txt`
  - Fixed operands: `-r note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `local-identity/fixture` · Output: `status`
  - Outcome / error: Zero indicates condition holds; false predicate is an expected contrast.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-cmd** · `m08.permissions-identity.inspect-access.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `icacls note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `icacls.exe` · `tool`
  - Input: `local-identity/fixture` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-5.1** · `m08.permissions-identity.inspect-access.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Acl -LiteralPath note.txt).Access`
  - Fixed operands: `-LiteralPath note.txt).Access`
  - Dependencies: `Get-Acl` · `tool`
  - Input: `local-identity/fixture` · Output: `object:FileSystemAccessRule`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`
- **windows-powershell-7** · `m08.permissions-identity.inspect-access.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Acl -LiteralPath note.txt).Access`
  - Fixed operands: `-LiteralPath note.txt).Access`
  - Dependencies: `Get-Acl` · `tool`
  - Input: `local-identity/fixture` · Output: `object:FileSystemAccessRule`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m04.permissions` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../process-job-control/README.md) · [Next](../system-resources/README.md)
