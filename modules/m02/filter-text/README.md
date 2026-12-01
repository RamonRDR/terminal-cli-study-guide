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

## Expected results

Two beta lines; absent produces no output. grep/findstr return 1 for these no-match cases; PowerShell predicate succeeds with no objects.

## Common errors

Substring matching is not exact-line matching; Select-String is case-insensitive by default.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Predict the number of matches and explain the status of no-match cases.

## Summary

Choose matching semantics intentionally; preserve duplicates.

## Navigation

[Guide](../../../README.md) · [Previous: Reading text](../read-text/README.md) · [Next: Sorting and transformation](../transform-text/README.md)
