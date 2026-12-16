# Text processing

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare text selection, counting and transformation operations

## Scope

One entry per logical intent. Fixed fictional operands only. Output types describe intended shape, not captured results. Encoding, locale, errors and object semantics differ. No native compatibility is inferred from a name.

Related lessons and projects (lookup only): [Reading text](../../modules/m02/read-text/README.md) · [Filtering text](../../modules/m02/filter-text/README.md) · [Sorting and transformation](../../modules/m02/transform-text/README.md) · [Encoding and line endings](../../modules/m02/encoding/README.md)

[Canonical catalog](../../curriculum/command-catalog.json) · [Technical specification](../../docs/specs/command-reference/README.md)

## Operations

### Read text (m08.text-processing.read-text)

Read the fictional ASCII note.txt; text interpretation is not an exact byte comparison.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.read-text.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cat note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `cat` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.read-text.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cat note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `cat` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.read-text.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cat note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `cat` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.read-text.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `type note.txt`
  - Fixed operands: `note.txt`
  - Dependencies: `builtin` · `shell`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.read-text.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt`
  - Fixed operands: `-LiteralPath note.txt`
  - Dependencies: `Get-Content` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.read-text.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt`
  - Fixed operands: `-LiteralPath note.txt`
  - Dependencies: `Get-Content` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Read first lines (m08.text-processing.first-lines)

Read at most the first two lines of the fixed text fixture, preserving order.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.first-lines.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `head -n 2 note.txt`
  - Fixed operands: `-n 2 note.txt`
  - Dependencies: `head` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.first-lines.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `head -n 2 note.txt`
  - Fixed operands: `-n 2 note.txt`
  - Dependencies: `head` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.first-lines.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `head -n 2 note.txt`
  - Fixed operands: `-n 2 note.txt`
  - Dependencies: `head` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.first-lines.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.first-lines.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt -TotalCount 2`
  - Fixed operands: `-LiteralPath note.txt -TotalCount 2`
  - Dependencies: `Get-Content` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.first-lines.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt -TotalCount 2`
  - Fixed operands: `-LiteralPath note.txt -TotalCount 2`
  - Dependencies: `Get-Content` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Read last lines (m08.text-processing.last-lines)

Read at most the last two lines of a regular text fixture, not a live log stream.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.last-lines.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tail -n 2 note.txt`
  - Fixed operands: `-n 2 note.txt`
  - Dependencies: `tail` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.last-lines.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tail -n 2 note.txt`
  - Fixed operands: `-n 2 note.txt`
  - Dependencies: `tail` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.last-lines.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `tail -n 2 note.txt`
  - Fixed operands: `-n 2 note.txt`
  - Dependencies: `tail` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.last-lines.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.last-lines.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt -Tail 2`
  - Fixed operands: `-LiteralPath note.txt -Tail 2`
  - Dependencies: `Get-Content` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.last-lines.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt -Tail 2`
  - Fixed operands: `-LiteralPath note.txt -Tail 2`
  - Dependencies: `Get-Content` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Match literal text (m08.text-processing.match-literal)

Select lines containing the literal token demo; distinguish no match from a read error.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.match-literal.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `grep -F demo note.txt`
  - Fixed operands: `-F demo note.txt`
  - Dependencies: `grep` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.match-literal.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `grep -F demo note.txt`
  - Fixed operands: `-F demo note.txt`
  - Dependencies: `grep` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.match-literal.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `grep -F demo note.txt`
  - Fixed operands: `-F demo note.txt`
  - Dependencies: `grep` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.match-literal.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `findstr /L /C:"demo" note.txt`
  - Fixed operands: `/L /C:"demo" note.txt`
  - Dependencies: `findstr.exe` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.match-literal.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Select-String -LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Fixed operands: `-LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Dependencies: `Select-String` · `tool`
  - Input: `text-file` · Output: `object:MatchInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.match-literal.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Select-String -LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Fixed operands: `-LiteralPath note.txt -SimpleMatch -CaseSensitive -Pattern 'demo'`
  - Dependencies: `Select-String` · `tool`
  - Input: `text-file` · Output: `object:MatchInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Match pattern (m08.text-processing.match-pattern)

Match lines beginning with demo; regex dialects differ, so this simple anchor is not general equivalence.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.match-pattern.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `grep '^demo' note.txt`
  - Fixed operands: `'^demo' note.txt`
  - Dependencies: `grep` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.match-pattern.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `grep '^demo' note.txt`
  - Fixed operands: `'^demo' note.txt`
  - Dependencies: `grep` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.match-pattern.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `grep '^demo' note.txt`
  - Fixed operands: `'^demo' note.txt`
  - Dependencies: `grep` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.match-pattern.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `findstr /R /B /C:"demo" note.txt`
  - Fixed operands: `/R /B /C:"demo" note.txt`
  - Dependencies: `findstr.exe` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Distinguish match, no match and read/syntax failure; check tool-specific statuses and records.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.match-pattern.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Select-String -LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Fixed operands: `-LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Dependencies: `Select-String` · `tool`
  - Input: `text-file` · Output: `object:MatchInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.match-pattern.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Select-String -LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Fixed operands: `-LiteralPath note.txt -CaseSensitive -Pattern '^demo'`
  - Dependencies: `Select-String` · `tool`
  - Input: `text-file` · Output: `object:MatchInfo`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Count lines (m08.text-processing.count-lines)

Count records in an ASCII fixture with a final newline; wc counts newline bytes, while PowerShell counts records.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.count-lines.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wc -l < note.txt`
  - Fixed operands: `-l < note.txt`
  - Dependencies: `wc` · `tool`
  - Input: `text-file` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.count-lines.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wc -l < note.txt`
  - Fixed operands: `-l < note.txt`
  - Dependencies: `wc` · `tool`
  - Input: `text-file` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.count-lines.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `wc -l < note.txt`
  - Fixed operands: `-l < note.txt`
  - Dependencies: `wc` · `tool`
  - Input: `text-file` · Output: `text:number`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.count-lines.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `find /v /c "" < note.txt`
  - Fixed operands: `/v /c "" < note.txt`
  - Dependencies: `find.exe` · `tool`
  - Input: `text-file` · Output: `text:number`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.count-lines.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Content -LiteralPath note.txt | Measure-Object).Count`
  - Fixed operands: `-LiteralPath note.txt | Measure-Object).Count`
  - Dependencies: `Get-Content`, `Measure-Object` · `tool`
  - Input: `text-file` · Output: `object:Int32`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.count-lines.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `(Get-Content -LiteralPath note.txt | Measure-Object).Count`
  - Fixed operands: `-LiteralPath note.txt | Measure-Object).Count`
  - Dependencies: `Get-Content`, `Measure-Object` · `tool`
  - Input: `text-file` · Output: `object:Int32`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Sort lines (m08.text-processing.sort-lines)

Sort fictional ASCII lines; locale and case behavior differ, so do not assume identical collation.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.sort-lines.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `LC_ALL=C sort note.txt`
  - Fixed operands: `sort note.txt`
  - Dependencies: `sort` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.sort-lines.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `LC_ALL=C sort note.txt`
  - Fixed operands: `sort note.txt`
  - Dependencies: `sort` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.sort-lines.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `LC_ALL=C sort note.txt`
  - Fixed operands: `sort note.txt`
  - Dependencies: `sort` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.sort-lines.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sort < note.txt`
  - Fixed operands: `< note.txt`
  - Dependencies: `sort.exe` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.sort-lines.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Fixed operands: `-LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Dependencies: `Get-Content`, `Sort-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.sort-lines.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Fixed operands: `-LiteralPath note.txt | Sort-Object -CaseSensitive`
  - Dependencies: `Get-Content`, `Sort-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Select unique lines (m08.text-processing.unique-lines)

Select distinct lines after sorting an ordinary fixture; uniq alone only merges adjacent duplicates.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.unique-lines.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `LC_ALL=C sort -u note.txt`
  - Fixed operands: `sort -u note.txt`
  - Dependencies: `sort` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.unique-lines.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `LC_ALL=C sort -u note.txt`
  - Fixed operands: `sort -u note.txt`
  - Dependencies: `sort` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.unique-lines.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `LC_ALL=C sort -u note.txt`
  - Fixed operands: `sort -u note.txt`
  - Dependencies: `sort` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.unique-lines.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.unique-lines.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Fixed operands: `-LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Dependencies: `Get-Content`, `Sort-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.unique-lines.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Fixed operands: `-LiteralPath note.txt | Sort-Object -Unique -CaseSensitive`
  - Dependencies: `Get-Content`, `Sort-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Replace text (m08.text-processing.replace-text)

Display a transformed copy replacing demo with sample; do not edit source in place.

Details: Only fixed shown operands are in scope; inspect tool help for other options.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.replace-text.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sed 's/demo/sample/g' note.txt`
  - Fixed operands: `'s/demo/sample/g' note.txt`
  - Dependencies: `sed` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.replace-text.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sed 's/demo/sample/g' note.txt`
  - Fixed operands: `'s/demo/sample/g' note.txt`
  - Dependencies: `sed` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.replace-text.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `sed 's/demo/sample/g' note.txt`
  - Fixed operands: `'s/demo/sample/g' note.txt`
  - Dependencies: `sed` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.replace-text.windows-cmd` · `unverified`. No safe exact variant specified; do not infer support or impossibility.
  - Fixed invocation: Not specified; do not execute.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.replace-text.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Fixed operands: `-LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Dependencies: `Get-Content`, `ForEach-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.replace-text.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Fixed operands: `-LiteralPath note.txt | ForEach-Object { $_ -creplace 'demo','sample' }`
  - Dependencies: `Get-Content`, `ForEach-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

### Select fields (m08.text-processing.select-fields)

Extract the first field from simple pipe-delimited fictional records; this is not a CSV parser.

Details: CMD FOR /F skips blank lines and collapses delimiter runs; fixture intentionally has no empty fields.

Fixture: note.txt ASCII lines demo, beta, demo, all newline terminated; records.txt A|2 and B|3 lines, no empty fields. Use LF/CRLF as appropriate.

Effect: Read or observe only; local output may be sensitive.

Safety: Use a disposable fixture or read-only local inspection; redact host data. Check tool availability, version and output.

- **ubuntu-bash** · `m08.text-processing.select-fields.ubuntu-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cut -d '|' -f 1 records.txt`
  - Fixed operands: `-d '|' -f 1 records.txt`
  - Dependencies: `cut` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-bash** · `m08.text-processing.select-fields.macos-bash` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cut -d '|' -f 1 records.txt`
  - Fixed operands: `-d '|' -f 1 records.txt`
  - Dependencies: `cut` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **macos-zsh** · `m08.text-processing.select-fields.macos-zsh` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `cut -d '|' -f 1 records.txt`
  - Fixed operands: `-d '|' -f 1 records.txt`
  - Dependencies: `cut` · `tool`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate exit status; consult tool-specific nonzero outcomes.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-cmd** · `m08.text-processing.select-fields.windows-cmd` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `for /f "tokens=1 delims=|" %I in (records.txt) do @echo %I`
  - Fixed operands: `/f "tokens=1 delims=|" %I in (records.txt) do @echo %I`
  - Dependencies: `builtin` · `shell`
  - Input: `text-file` · Output: `text`
  - Outcome / error: Inspect immediate ERRORLEVEL where documented and actual output/state; no universal CMD builtin status contract. %ERRORLEVEL% needs command extensions and no variable named ERRORLEVEL (clear it with set "ERRORLEVEL=" first).
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-5.1** · `m08.text-processing.select-fields.windows-powershell-5.1` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Fixed operands: `-LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Dependencies: `Get-Content`, `ForEach-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`
- **windows-powershell-7** · `m08.text-processing.select-fields.windows-powershell-7` · `documentary`. Illustrative syntax; no native credit.
  - Fixed invocation: `Get-Content -LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Fixed operands: `-LiteralPath records.txt | ForEach-Object { ($_ -split '\|', 2)[0] }`
  - Dependencies: `Get-Content`, `ForEach-Object` · `tool`
  - Input: `text-file` · Output: `object:String`
  - Outcome / error: Inspect success and error records; ErrorAction Stop when applicable. False Boolean can be valid, not a native exit code.
  - Evidence: `none` · `m02.read-text` · `lookup-only`

## Navigation

[Guide](../../README.md) · [Previous](../file-search/README.md) · [Next](../streams-pipelines/README.md)
