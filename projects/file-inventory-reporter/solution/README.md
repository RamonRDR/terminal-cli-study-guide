# File Inventory Reporter: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own version first. This is one complete answer, not the only one: compare what it checks and what it leaves unchanged, not the wording. It prints the report only when the whole inventory is right.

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

With the two fixture files, every run returns status 0 and this report:

```text
data/a.txt|1
data/demo report.txt|3
count=2
```

An extra, hidden or missing entry, a directory or another size returns status 2, no report and `error=unexpected-inventory`. The data directory stays unchanged.

Status 9 means an unexpected failure, such as a denied write. Stop and inspect the root before you try again.

## Why it works

- Paths and sizes come from the disk. The expected rows are written separately and are used only in the comparison.
- Hidden entries count. A plain * in Bash, or DIR without /a in CMD, would not see them and the report would look right.
- Names are never split at the space: quotes in Bash and Zsh, delims= in CMD, -LiteralPath in PowerShell.
- The order does not depend on the language of the system: LC_ALL=C in Bash and Zsh, an ordinal sort in PowerShell. DIR /on in CMD is enough for these two fixed names, not for any set of names.

## Evidence to submit

- Shell and version, exact command, status, stdout and stderr of every run.
- The size of each file measured with another command, such as ls -l or dir.
- The two reports of the valid root, identical, and data unchanged between them.
- One rejection for each contrast: extra.txt, a missing file and a wrong size.

## Other good answers

- A report saved to a file outside data instead of stdout.
- A specific message for each rejection, as long as no report is accepted.
- Not enough: printing the three expected lines after checking only that the files exist.

## Navigation

[Back to the project](../README.md)
