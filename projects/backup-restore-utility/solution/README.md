# Backup & Restore Utility: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own version first. This is one complete answer, not the only one: compare what it checks and what it leaves unchanged, not the wording. It checks the three directories before the first copy.

## The solution

| Shell | File | Command, from the root |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Save the script one folder above the private root, so that it never appears in the inventory. If you copy the CMD text by hand, save it with CRLF line endings. Do not change the execution policy: if it blocks the script, only read the example.

The unit tests run these exact files. CI covers Bash on Linux, and CMD, PowerShell 5.1 and PowerShell 7 on Windows. Zsh was tested only on Linux, outside CI. macOS is not verified.

## Expected results

| Situation | Status | Output | Root afterwards |
| --- | --- | --- | --- |
| Only source | 0 | `restored` | source unchanged; backup and restored with the same two files |
| source and a valid backup | 0 | `restored` | Only restored is new |
| The three directories, all valid | 0 | `already-verified` | Unchanged |
| source is not the fixture | 2 | `error=source` | Unchanged |
| Backup with ABD instead of ABC | 2 | `error=backup` | Unchanged, no restored directory |
| restored is occupied | 2 | `error=restored` | Unchanged, KEEP still there |
| restored exists without a backup | 2 | `error=backup-missing` | Unchanged |

Status 9 means an unexpected failure, such as a denied write. Stop and inspect the root before you try again.

## Why it works

- A backup is useful only if it can be restored. The backup is verified before anything is restored from it.
- The bytes are compared, not the sizes. ABD has the same three bytes in length as ABC.
- The three directories are compared with the same fixture. If each one is equal to it, they are equal to each other.
- Files are copied by name to a directory that this run created. There is no wildcard, recursion or overwrite.

## Evidence to submit

- Shell and version, exact command, status, stdout and stderr of every run.
- Inventory and SHA-256 of the six files. Each name has the same hash in the three directories.
- Modification times equal before and after the repeat.
- The two contrasts, each one in its own root.
- What to do after status 9: keep source, inspect the incomplete directory, remove only the files that you recognize and run again.

## Other good answers

- Compare hashes instead of bytes, or compare each copy directly with source.
- Separate backup and restore commands, if restore verifies the backup again.
- Not enough: trusting the status of cp or copy. It says that the copy ended, not that the source was the expected one.

## Navigation

[Back to the project](../README.md)
