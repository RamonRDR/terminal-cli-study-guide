# Log Analyzer: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own version first. This is one complete answer, not the only one: compare what it checks and what it leaves unchanged, not the wording. It validates the whole log before it counts anything for the summary.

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

With the four fixture records, every run returns status 0 and this summary:

```text
INFO=2
WARN=1
ERROR=1
```

Every rejection returns status 2, prints no summary and leaves events.log unchanged:

| Message | Cause |
| --- | --- |
| `error=syntax` | A record out of the grammar: unknown level, extra separator, uppercase letter, blank line or no final newline |
| `error=semantic` | Valid records, but the counts are not 2, 1 and 1 |
| `error=input` | events.log is missing or is not a regular file |

Status 9 means an unexpected failure, such as a denied write. Stop and inspect the root before you try again.

## Why it works

- The pattern covers the full line, from start to end. Without the anchors, xINFO|a or INFO|a|b would pass.
- Syntax and meaning are separate checks. A log can be well formed and still not be the expected one.
- In CMD, FOR /F skips blank lines. The script first asks FINDSTR /V for any invalid line, and then compares the number of physical lines, numbered by FINDSTR /N, with the records read by FOR /F.
- FINDSTR ranges can follow the order of the language, so [a-z] can accept uppercase letters. The script lists the letters one by one.

## Evidence to submit

- Shell and version, exact command, status, stdout and stderr of every run.
- The counts made by hand from the four records: 2, 1 and 1.
- One malformed log and one valid log with wrong counts, both rejected.
- The hash or the bytes of events.log, equal before and after two valid runs.

## Other good answers

- Use grep -c for each level after a grep -vE that finds no invalid line.
- Not enough: counting the lines that contain INFO. It ignores malformed records and can count the word in the wrong field.

## Navigation

[Back to the project](../README.md)
