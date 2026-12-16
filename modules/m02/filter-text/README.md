# Filtering text

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Select matching lines or objects using appropriate patterns

## Prerequisites

[Reading text](../read-text/README.md)

## Concepts

Literal and regex matching differ; full-line matching excludes longer records. Case and pattern dialects vary. Select-String emits MatchInfo objects; Where-Object filters by predicate.

## Examples

Use a new verified disposable M00 lab, no links/junctions or preexisting output. Create records.txt with beta, alpha, beta, gamma, one word per line, final newline, UTF-8 without BOM and native line endings. Examples are instructional; only fixed cases in the [M02 evidence scope](../../../docs/specs/pipelines-redirection-text/README.md) are tested by CI. No Git Bash, WSL or emulator certification.

POSIX: `grep -Fx beta records.txt`; `grep -Fx absent records.txt`. CMD: `findstr /x /l /c:"beta" records.txt`; repeat with absent. PowerShell: `Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' }`; repeat with absent. Optional `Select-String -LiteralPath records.txt -SimpleMatch -Pattern 'beta' | ForEach-Object { $_.Line }`.

Create a separate contrast.txt with the following 13 lines in order (same encoding and line endings):

```text
beta
alpha
beta
gamma
Beta
betamax
prebeta
a.*
aZ
za
betabeta
Alpha
a.*
```

POSIX: `grep -Fx beta contrast.txt`; `grep -F beta contrast.txt`; `grep -Fix beta contrast.txt`; `grep -Fx 'a.*' contrast.txt`; `grep -Ex 'a.*' contrast.txt`; `grep -Fx bet contrast.txt`; `grep -E 'a.*' contrast.txt`; `grep -F bet contrast.txt`.

CMD: `findstr /x /l /c:"beta" contrast.txt`; `findstr /l /c:"beta" contrast.txt`; `findstr /i /x /l /c:"beta" contrast.txt`; `findstr /x /l /c:"a.*" contrast.txt`; `findstr /x /r /c:"a.*" contrast.txt`; `findstr /x /l /c:"bet" contrast.txt`; `findstr /r /c:"a.*" contrast.txt`; `findstr /l /c:"bet" contrast.txt`.

PowerShell: `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'beta' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -clike '*beta*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ieq 'beta' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'a.*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -cmatch '^a.*$' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'bet' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -cmatch 'a.*' }`; `Get-Content -LiteralPath contrast.txt | Where-Object { $_ -clike '*bet*' }`.

## Expected results

Two beta lines; absent produces no output. grep/findstr return 1 for these no-match cases; PowerShell predicate succeeds with no objects.

Contrast results in command order: exact beta → beta, beta; substring → beta, beta, betamax, prebeta, betabeta; ignoring case → beta, beta, Beta; literal a.* → a.*, a.*; whole-line regex → alpha, a.*, aZ, a.*; exact bet → no records; unanchored regex → all 13 lines; substring bet → the same five substring records. Preserve order and duplicates. Immediately after each filter (before any other command), inspect `echo $?` in Bash/Zsh, `echo %ERRORLEVEL%` in CMD (separate command, not inside a compound block), or `$?` for the PowerShell cmdlet pipeline. Native grep/findstr return 0 for matches and 1 for these no-match examples; PowerShell returns True for the successful empty pipeline. A native command's `$LASTEXITCODE` is not the cmdlet pipeline status. In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

## Common errors

Substring matching is not exact-line matching; Select-String is case-insensitive by default.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Predict each ordered result before executing; compare exact vs substring, case, literal vs regex, anchored vs unanchored and exact bet vs substring bet. Explain why changing one option can change output without changing the file.

## Summary

Choose matching semantics intentionally; preserve duplicates.

## Navigation

[Guide](../../../README.md) · [Previous: Reading text](../read-text/README.md) · [Next: Sorting and transformation](../transform-text/README.md)
