# File search and metadata

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare search and metadata inspection operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [File discovery](../../modules/m01/search-files/README.md) · [Metadata and links](../../modules/m01/metadata-links/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Find by name (m08.file-search.find-by-name)

Search the bounded demo tree for the literal filename note.txt; no links in the fixture.

Details: Keep the fixture to ordinary visible non-system entries with exact known membership; CMD wildcards and case rules can also match short names or differently cased names, so compare against the known list.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.find-by-name.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -name note.txt`
  - Fixed operands: `demo -type f -name note.txt`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-name.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -name note.txt`
  - Fixed operands: `demo -type f -name note.txt`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-name.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -name note.txt`
  - Fixed operands: `demo -type f -name note.txt`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-name.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir /s /b /a-d demo\note.txt`
  - Fixed operands: `/s /b /a-d demo\note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-name.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Fixed operands: `-LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Dependencies: `Get-ChildItem`, `Where-Object` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-name.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Fixed operands: `-LiteralPath demo -Recurse -File | Where-Object Name -CEQ 'note.txt'`
  - Dependencies: `Get-ChildItem`, `Where-Object` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

### Find by extension (m08.file-search.find-by-extension)

Select regular files matching the txt extension; matching case rules vary by shell and filesystem.

Details: Keep the fixture to ordinary visible non-system entries with exact known membership; CMD wildcards and case rules can also match short names or differently cased names, so compare against the known list.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.find-by-extension.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -name '*.txt'`
  - Fixed operands: `demo -type f -name '*.txt'`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-extension.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -name '*.txt'`
  - Fixed operands: `demo -type f -name '*.txt'`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-extension.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -name '*.txt'`
  - Fixed operands: `demo -type f -name '*.txt'`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-extension.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir /s /b /a-d demo\*.txt`
  - Fixed operands: `/s /b /a-d demo\*.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-extension.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Fixed operands: `-LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-extension.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Fixed operands: `-LiteralPath demo -Recurse -File -Filter '*.txt'`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

### Find by type (m08.file-search.find-by-type)

Select regular files rather than directories; ordinary fixture only, links excluded by preflight.

Details: Keep the fixture to ordinary visible non-system entries with exact known membership; CMD wildcards and case rules can also match short names or differently cased names, so compare against the known list.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.find-by-type.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f`
  - Fixed operands: `demo -type f`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-type.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f`
  - Fixed operands: `demo -type f`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-type.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f`
  - Fixed operands: `demo -type f`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-type.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `dir /s /b /a-d demo`
  - Fixed operands: `/s /b /a-d demo`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-type.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -File -Recurse`
  - Fixed operands: `-LiteralPath demo -File -Recurse`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-type.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -File -Recurse`
  - Fixed operands: `-LiteralPath demo -File -Recurse`
  - Dependencies: `Get-ChildItem` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

### Find by size (m08.file-search.find-by-size)

Find ordinary files larger than three bytes; use a byte unit rather than rounded block sizes.

Details: Keep the fixture to ordinary visible non-system entries with exact known membership; CMD wildcards and case rules can also match short names or differently cased names, so compare against the known list.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.find-by-size.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -size +3c`
  - Fixed operands: `demo -type f -size +3c`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-size.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -size +3c`
  - Fixed operands: `demo -type f -size +3c`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-size.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -size +3c`
  - Fixed operands: `demo -type f -size +3c`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-size.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-size.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Fixed operands: `-LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Dependencies: `Get-ChildItem`, `Where-Object` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-size.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Fixed operands: `-LiteralPath demo -File -Recurse | Where-Object Length -GT 3`
  - Dependencies: `Get-ChildItem`, `Where-Object` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

### Find by modification time (m08.file-search.find-by-modification)

Find files modified within the tool's last-day window; boundary rounding and clock matter.

Details: BSD find -mtime -1 rounds elapsed age up to whole 24-hour periods, so a recent file can be excluded; GNU and BSD are not equivalent. Contrast with controlled timestamps and keep the local-calendar boundary in mind.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.find-by-modification.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -mtime -1`
  - Fixed operands: `demo -type f -mtime -1`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.find-by-modification.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -mtime -1`
  - Fixed operands: `demo -type f -mtime -1`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.find-by-modification.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find demo -type f -mtime -1`
  - Fixed operands: `demo -type f -mtime -1`
  - Dependencies: `find` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.find-by-modification.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.find-by-modification.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Fixed operands: `-LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Dependencies: `Get-ChildItem`, `Where-Object`, `Get-Date` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.find-by-modification.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-ChildItem -LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Fixed operands: `-LiteralPath demo -File -Recurse | Where-Object LastWriteTime -GT (Get-Date).AddDays(-1)`
  - Dependencies: `Get-ChildItem`, `Where-Object`, `Get-Date` · `tool`
  - Input: `fixture-path` · Output: `object:FileInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

### Inspect file size (m08.file-search.inspect-file-size)

Inspect the logical byte length of note.txt, not allocated storage blocks.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.inspect-file-size.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -c '%s' note.txt`
  - Fixed operands: `-c '%s' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `fixture-path` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-file-size.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%z' note.txt`
  - Fixed operands: `-f '%z' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `fixture-path` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-file-size.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%z' note.txt`
  - Fixed operands: `-f '%z' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `fixture-path` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-file-size.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for %I in (note.txt) do @echo %~zI`
  - Fixed operands: `%I in (note.txt) do @echo %~zI`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `text:number`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-file-size.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath note.txt).Length`
  - Fixed operands: `-LiteralPath note.txt).Length`
  - Dependencies: `Get-Item` · `tool`
  - Input: `fixture-path` · Output: `object:Int64`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-file-size.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath note.txt).Length`
  - Fixed operands: `-LiteralPath note.txt).Length`
  - Dependencies: `Get-Item` · `tool`
  - Input: `fixture-path` · Output: `object:Int64`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

### Inspect timestamps (m08.file-search.inspect-timestamps)

Inspect file modification information; GNU and BSD stat fields differ and creation time is not universal.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.inspect-timestamps.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -c '%y' note.txt`
  - Fixed operands: `-c '%y' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-timestamps.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%Sm' note.txt`
  - Fixed operands: `-f '%Sm' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-timestamps.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `stat -f '%Sm' note.txt`
  - Fixed operands: `-f '%Sm' note.txt`
  - Dependencies: `stat` · `tool`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-timestamps.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for %I in (note.txt) do @echo %~tI`
  - Fixed operands: `%I in (note.txt) do @echo %~tI`
  - Dependencies: `builtin` · `shell`
  - Input: `fixture-path` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-timestamps.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath note.txt).LastWriteTime`
  - Fixed operands: `-LiteralPath note.txt).LastWriteTime`
  - Dependencies: `Get-Item` · `tool`
  - Input: `fixture-path` · Output: `object:DateTime`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-timestamps.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath note.txt).LastWriteTime`
  - Fixed operands: `-LiteralPath note.txt).LastWriteTime`
  - Dependencies: `Get-Item` · `tool`
  - Input: `fixture-path` · Output: `object:DateTime`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

### Inspect link target (m08.file-search.inspect-link-target)

Inspect a pre-created disposable symbolic link named demo-link without opening its target; platform properties differ.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: Small ordinary demo/ tree with known lengths and timestamps. Only link inspection uses pre-created demo-link, never follow its target.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.file-search.inspect-link-target.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `readlink demo-link`
  - Fixed operands: `demo-link`
  - Dependencies: `readlink` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-bash** · `m08.file-search.inspect-link-target.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `readlink demo-link`
  - Fixed operands: `demo-link`
  - Dependencies: `readlink` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **macos-zsh** · `m08.file-search.inspect-link-target.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `readlink demo-link`
  - Fixed operands: `demo-link`
  - Dependencies: `readlink` · `tool`
  - Input: `fixture-path` · Output: `text:path`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-cmd** · `m08.file-search.inspect-link-target.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-5.1** · `m08.file-search.inspect-link-target.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath demo-link).Target`
  - Fixed operands: `-LiteralPath demo-link).Target`
  - Dependencies: `Get-Item` · `tool`
  - Input: `fixture-path` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`
- **windows-powershell-7** · `m08.file-search.inspect-link-target.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Item -LiteralPath demo-link).Target`
  - Fixed operands: `-LiteralPath demo-link).Target`
  - Dependencies: `Get-Item` · `tool`
  - Input: `fixture-path` · Output: `object`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m01.search-files` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../file-management/README.md) · [Next](../text-processing/README.md)
