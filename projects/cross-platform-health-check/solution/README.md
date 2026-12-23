# Cross-Platform Health Check: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own version first. This is one complete answer, not the only one: compare what it checks and what it leaves unchanged, not the wording. The PowerShell version checks cmd.exe, so it is only for Windows.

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

With the fixture, the status is 0 and the report has four lines. The first two depend on the machine. An example from Linux:

```text
os=linux
shell=bash 5.2.21(1)-release
tool=OK
read=OK
```

On Windows the first line is os=windows, and the second starts with shell=cmd or shell=powershell, followed by the version. For CMD this number is the Windows build.

If health.txt is missing or has other bytes, the status is 2, there is no report and stderr has `error=read`. The other checks fail in the same way, with os, shell or tool in the message.

Status 9 means an unexpected failure, such as a denied write. Stop and inspect the root before you try again.

## Why it works

- The report is printed only at the end, after all checks. A partial report cannot be confused with a healthy one.
- The system and the version are observed at run time. The script reads the variable of the shell that runs it, not $SHELL, which names the login shell.
- The path of the tool is compared with the known system file. It is never executed or printed, because a path can contain the user name.
- OK has a narrow meaning: this tool was found and this file was read. It says nothing about disk, memory or network.

## Evidence to submit

- Shell and version, exact command, status, stdout and stderr of every run.
- The system and the version confirmed by another command, such as uname -s and bash --version, or ver.
- The rejection without health.txt and the unchanged root.
- A comparison table with only the systems you really used. Mark the others as not tested.

## Other good answers

- More detail in the shell field, if it has no path, user or machine name.
- A list of failed checks instead of only the first one, always with status 2.
- Not enough: uname -a or systeminfo. They show the machine name and much more than the project allows.

## Navigation

[Back to the project](../README.md)
