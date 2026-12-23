# Workspace Builder: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own version first. This is one complete answer, not the only one: compare what it checks and what it leaves unchanged, not the wording. It creates the workspace only in an empty root.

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
| Empty root | 0 | `created` | The three directories and the READY file |
| Exact workspace already there | 0 | `unchanged` | Unchanged |
| Anything else: output is a file, a directory is missing, an extra entry or other bytes | 2 | `error=conflict` | Unchanged |

Status 9 means an unexpected failure, such as a denied write. Stop and inspect the root before you try again.

## Why it works

- One check, exact_workspace, answers two questions: is the work already done, and did the creation succeed. The success message comes only after that check.
- A root that is neither empty nor exact is a conflict. The script decides this before the first write, so there is nothing to undo.
- The file is compared by bytes. A file READY with a final newline has six bytes and is rejected.
- Creation refuses an existing file: noclobber in Bash and Zsh, CreateNew in PowerShell. CMD has no equivalent, so it depends on the check of the empty root and on a single writer.

## Evidence to submit

- Shell and version, exact command, status, stdout and stderr of every run.
- Inventory with types, sizes and modification times before the first run, after it and after the repeat. The last two are equal.
- In the conflict root, output still has the four bytes KEEP and no other entry exists.
- The external sentinel, equal before and after.

## Other good answers

- Another message or other names for the functions, with the same three statuses.
- Not enough: mkdir -p followed by a write. It looks repeatable, but it accepts a partial tree and rewrites the file.

## Navigation

[Back to the project](../README.md)
