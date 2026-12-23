# Resilient Automation Pipeline: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own version first. This is one complete answer, not the only one: compare what it checks and what it leaves unchanged, not the wording. It has four steps: validate, look, stage and publish.

## The solution

| Shell | File | Command, from the root |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Save the script one folder above the private root, so that it never appears in the inventory. If you copy the CMD text by hand, save it with CRLF line endings. Do not change the execution policy: if it blocks the script, only read the example. To inject the failure, add the argument inject to the command.

The unit tests run these exact files. CI covers Bash on Linux, and CMD, PowerShell 5.1 and PowerShell 7 on Windows. Zsh was tested only on Linux, outside CI. macOS is not verified.

## Expected results

After a good run, result.txt has one line:

```text
total=5
```

| Situation | Status | Output | Root afterwards |
| --- | --- | --- | --- |
| Valid input, no result | 0 | `published` | result.txt is new, no stage.txt |
| Repeat | 0 | `unchanged` | Unchanged |
| inject, with or without a previous result | 7 | `error=injected` | Unchanged, no stage.txt |
| Malformed record, repeated ID, a third or a blank record, no final newline | 2 | `error=input` | Unchanged |
| Valid records with another total | 2 | `error=total` | Unchanged |
| result.txt has other content | 2 | `error=result-conflict` | Unchanged |
| stage.txt already exists | 2 | `error=stage-exists` | Unchanged |
| Unknown argument | 2 | `error=mode` | Unchanged |

In CMD the input lines and the result end with CRLF. In the other shells the result ends with LF. Do not mix shells in the same root.

Status 9 means an unexpected failure, such as a denied write. Stop and inspect the root before you try again.

## Why it works

- result.txt never holds partial content. The work happens in stage.txt, and the rename comes only after the staged bytes are read again and compared.
- The total is calculated from the input, and the expected record is written separately. If the sum were wrong, the comparison would find it.
- In CMD, SET /P reads only the first line and FOR /F skips blank lines. The script compares the SHA-256 of the record, so an extra line cannot hide.
- The repeat still validates the input and the previous result. It only skips the writing.
- The script removes stage.txt only if this run created it. A file that was already there may be evidence of another failure, so it stops.

## Evidence to submit

- Shell and version, exact command, status, stdout and stderr of every run.
- One line for each phase: input valid, total calculated, stage verified, result published.
- Bytes and modification time of result.txt, equal after the repeat and after the injected failure.
- orders.txt unchanged in every root, and the external sentinel too.
- The limit: this protects against failures in the middle of the run, not against another program writing in the same root.

## Other good answers

- A trap in Bash or Zsh that removes the owned stage.txt on any exit.
- A separate log of the phases, outside the root.
- Not enough: writing directly to result.txt and deleting it on failure. A previous good result would be lost.

## Navigation

[Back to the project](../README.md)
