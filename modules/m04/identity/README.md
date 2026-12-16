# Identity and least privilege

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Inspect identity without requiring administrative elevation

## Prerequisites

[Permissions and access](../permissions/README.md)

## Concepts

Authentication establishes identity; authorization evaluates allowed actions. POSIX effective user and group IDs can differ from real IDs; Windows access tokens and group membership are not interchangeable with effective elevation. Least privilege means using only permissions necessary for a task.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

Linux Bash/macOS Bash or Zsh: `id -u` and `id -g` privately inspect effective numeric identities; `id` can include group names, illustrative only. Check UID is not zero before proceeding; compare with the training account, not a hard-coded UID. CMD: `whoami` locally in the dedicated training account; `whoami /groups` illustrates group membership but is not a proof of elevation, and raw output is not part of the activity.

PowerShell 5.1/7: `[System.Security.Principal.WindowsIdentity]::GetCurrent()` represents the current identity; do not print that object. Use `([System.Security.Principal.WindowsPrincipal]::new([System.Security.Principal.WindowsIdentity]::GetCurrent())).IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)` to inspect the current principal's administrator-role membership as a boolean, not to enumerate SIDs. This is a Windows role check, not a complete security policy assessment. If the result is True, or non-elevated status cannot be established, stop live practice. CMD learners must separately verify the session is non-elevated using trusted account/session controls; whoami alone cannot do so.

Fictional identities: account A effective UID 1001, non-elevated; account B effective UID 0; Windows token C administrator-role false, D true. Treat these as examples, not machine values.

## Expected results

An identity can be inspected without elevation. POSIX root UID 0 is a stop condition. Windows role membership is one indicator; a false result is not proof that all permissions are restricted. Report only training identity match and non-elevated condition verified or unknown.

## Common errors

Do not confuse login name with effective authorization, account membership with elevated token, or inspect all tokens. Do not assume administrator access is required to read a simple file.

## Safety

No sudo, runas, administrator launch, impersonation, account/group changes or real credentials. Do not copy real identity names, SIDs or groups into reports. Stop when privilege or account cannot be verified; use fictional activity.

## Guided activity

For fictional A, B, C, D decide whether to proceed, stop or require more evidence, explaining the difference between identity and authorization. If live training session verified, record only identity-match and privilege-check result.

## Summary

Know which identity acts, check only necessary privileges, never elevate just to make an exercise pass.

## Navigation

[Guide](../../../README.md) · [Previous: Permissions and access](../permissions/README.md) · [Next: System and resource information](../system-info/README.md)
