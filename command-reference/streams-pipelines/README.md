# Streams and pipelines

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare redirection and pipeline operations without assuming equivalent output types

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Input and output streams](../../modules/m02/streams/README.md) · [Redirection](../../modules/m02/redirection/README.md) · [Pipelines and objects](../../modules/m02/pipelines/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Write stdout (m08.streams-pipelines.write-stdout)

Emit a fixed marker on standard output; PowerShell success output is an object stream before native conversion.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.streams-pipelines.write-stdout.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo`
  - Fixed operands: `'%s\n' demo`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.write-stdout.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo`
  - Fixed operands: `'%s\n' demo`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.write-stdout.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo`
  - Fixed operands: `'%s\n' demo`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.write-stdout.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo`
  - Fixed operands: `demo`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.write-stdout.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo'`
  - Fixed operands: `'demo'`
  - Dependencies: `Write-Output` · `tool`
  - Input: `literal-marker` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.write-stdout.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo'`
  - Fixed operands: `'demo'`
  - Dependencies: `Write-Output` · `tool`
  - Input: `literal-marker` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`

### Write stderr (m08.streams-pipelines.write-stderr)

Emit a fictional diagnostic; PowerShell error records are not identical to native stderr bytes.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.streams-pipelines.write-stderr.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo-error >&2`
  - Fixed operands: `'%s\n' demo-error >&2`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text:stderr`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.write-stderr.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo-error >&2`
  - Fixed operands: `'%s\n' demo-error >&2`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text:stderr`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.write-stderr.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo-error >&2`
  - Fixed operands: `'%s\n' demo-error >&2`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text:stderr`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.write-stderr.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo-error 1>&2`
  - Fixed operands: `demo-error 1>&2`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `text:stderr`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.write-stderr.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Error 'demo-error'`
  - Fixed operands: `'demo-error'`
  - Dependencies: `Write-Error` · `tool`
  - Input: `literal-marker` · Output: `object:ErrorRecord`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.write-stderr.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Error 'demo-error'`
  - Fixed operands: `'demo-error'`
  - Dependencies: `Write-Error` · `tool`
  - Input: `literal-marker` · Output: `object:ErrorRecord`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`

### Redirect stdout (m08.streams-pipelines.redirect-stdout)

Redirect a fixed marker to a new owned file; output redirection may truncate, and encoding differs.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.streams-pipelines.redirect-stdout.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo > fresh.txt`
  - Fixed operands: `'%s\n' demo > fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.redirect-stdout.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo > fresh.txt`
  - Fixed operands: `'%s\n' demo > fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.redirect-stdout.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo > fresh.txt`
  - Fixed operands: `'%s\n' demo > fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.redirect-stdout.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo>fresh.txt`
  - Fixed operands: `demo>fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.redirect-stdout.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo' > fresh.txt`
  - Fixed operands: `'demo' > fresh.txt`
  - Dependencies: `Write-Output` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.redirect-stdout.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo' > fresh.txt`
  - Fixed operands: `'demo' > fresh.txt`
  - Dependencies: `Write-Output` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`

### Append stdout (m08.streams-pipelines.append-stdout)

Append success output to a verified owned file; check prior encoding before mixing streams.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.streams-pipelines.append-stdout.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo >> note.txt`
  - Fixed operands: `'%s\n' demo >> note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.append-stdout.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo >> note.txt`
  - Fixed operands: `'%s\n' demo >> note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.append-stdout.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo >> note.txt`
  - Fixed operands: `'%s\n' demo >> note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.append-stdout.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo>>note.txt`
  - Fixed operands: `demo>>note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.append-stdout.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo' >> note.txt`
  - Fixed operands: `'demo' >> note.txt`
  - Dependencies: `Write-Output` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.append-stdout.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo' >> note.txt`
  - Fixed operands: `'demo' >> note.txt`
  - Dependencies: `Write-Output` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`

### Redirect stderr (m08.streams-pipelines.redirect-stderr)

Capture a fixed diagnostic into a new file; PowerShell formats error records rather than preserving native bytes.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.streams-pipelines.redirect-stderr.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Fixed operands: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.redirect-stderr.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Fixed operands: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.redirect-stderr.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(printf '%s\n' demo-error >&2) 2> fresh.txt`
  - Fixed operands: `'%s\n' demo-error >&2) 2> fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.redirect-stderr.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(echo demo-error 1>&2) 2>fresh.txt`
  - Fixed operands: `demo-error 1>&2) 2>fresh.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.redirect-stderr.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Error 'demo-error' 2> fresh.txt`
  - Fixed operands: `'demo-error' 2> fresh.txt`
  - Dependencies: `Write-Error` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.redirect-stderr.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Error 'demo-error' 2> fresh.txt`
  - Fixed operands: `'demo-error' 2> fresh.txt`
  - Dependencies: `Write-Error` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`

### Merge streams (m08.streams-pipelines.merge-streams)

Combine success and diagnostic streams into a new owned file; order and type are environment-dependent.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Creates or changes owned fixture paths.

Safety: Verify trusted root, parent and exact target; reject links, junctions and occupied new destinations. Existing append targets must be owned regular files. Compare prior state and cleanup.

- **ubuntu-bash** · `m08.streams-pipelines.merge-streams.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Fixed operands: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.merge-streams.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Fixed operands: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.merge-streams.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(printf '%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Fixed operands: `'%s\n' demo; printf '%s\n' error >&2) > fresh.txt 2>&1`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.merge-streams.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(echo demo & echo error 1>&2) >fresh.txt 2>&1`
  - Fixed operands: `demo & echo error 1>&2) >fresh.txt 2>&1`
  - Dependencies: `builtin` · `shell`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.merge-streams.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `& { Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Fixed operands: `{ Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Dependencies: `Write-Output`, `Write-Error` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.merge-streams.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `& { Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Fixed operands: `{ Write-Output 'demo'; Write-Error 'error' } > fresh.txt 2>&1`
  - Dependencies: `Write-Output`, `Write-Error` · `tool`
  - Input: `literal-marker` · Output: `state`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`

### Pipe output (m08.streams-pipelines.pipe-output)

Pipe fixed output to a consumer; inspect both stages and distinguish text pipes from object pipelines.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.streams-pipelines.pipe-output.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo | grep -F demo`
  - Fixed operands: `'%s\n' demo | grep -F demo`
  - Dependencies: `builtin`, `grep` · `tool`
  - Input: `text-stream` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.pipe-output.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo | grep -F demo`
  - Fixed operands: `'%s\n' demo | grep -F demo`
  - Dependencies: `builtin`, `grep` · `tool`
  - Input: `text-stream` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.pipe-output.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `printf '%s\n' demo | grep -F demo`
  - Fixed operands: `'%s\n' demo | grep -F demo`
  - Dependencies: `builtin`, `grep` · `tool`
  - Input: `text-stream` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.pipe-output.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `echo demo|findstr /L demo`
  - Fixed operands: `demo|findstr /L demo`
  - Dependencies: `builtin`, `findstr.exe` · `tool`
  - Input: `text-stream` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.pipe-output.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo' | Where-Object { $_ -ceq 'demo' }`
  - Fixed operands: `'demo' | Where-Object { $_ -ceq 'demo' }`
  - Dependencies: `Write-Output`, `Where-Object` · `tool`
  - Input: `objects` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.pipe-output.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Write-Output 'demo' | Where-Object { $_ -ceq 'demo' }`
  - Fixed operands: `'demo' | Where-Object { $_ -ceq 'demo' }`
  - Dependencies: `Write-Output`, `Where-Object` · `tool`
  - Input: `objects` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.streams` · `lookup-only`

### Provide standard input (m08.streams-pipelines.provide-stdin)

Provide fixed file contents to a consumer that reads stdin; PowerShell object input is a different mechanism.

Details: PowerShell input is not portable POSIX stdin redirection; no exact variant asserted.

Fixture: Fictional demo/error markers; regular note.txt with known lines and fresh.txt absent except owned append target. Compare bytes only under stated encoding.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.streams-pipelines.provide-stdin.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wc -l < note.txt`
  - Fixed operands: `-l < note.txt`
  - Dependencies: `wc` · `tool`
  - Input: `text-stream` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-bash** · `m08.streams-pipelines.provide-stdin.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wc -l < note.txt`
  - Fixed operands: `-l < note.txt`
  - Dependencies: `wc` · `tool`
  - Input: `text-stream` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **macos-zsh** · `m08.streams-pipelines.provide-stdin.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wc -l < note.txt`
  - Fixed operands: `-l < note.txt`
  - Dependencies: `wc` · `tool`
  - Input: `text-stream` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-cmd** · `m08.streams-pipelines.provide-stdin.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find /v /c "" < note.txt`
  - Fixed operands: `/v /c "" < note.txt`
  - Dependencies: `find.exe` · `tool`
  - Input: `text-stream` · Output: `text:number`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-5.1** · `m08.streams-pipelines.provide-stdin.windows-powershell-5.1` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m02.streams` · `lookup-only`
- **windows-powershell-7** · `m08.streams-pipelines.provide-stdin.windows-powershell-7` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m02.streams` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../text-processing/README.md) · [Next](../environment-config/README.md)
