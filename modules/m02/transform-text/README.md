# Sorting and transformation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Sort, count and transform sample records

## Prerequisites

[Filtering text](../filter-text/README.md)

## Concepts

Sorting changes order, not membership. Count and deduplication are distinct; uniq collapses adjacent duplicates. Locale affects ordering; text fields differ from object properties.

## Examples

Use a new verified disposable M00 lab, no links/junctions or preexisting output. Create records.txt with beta, alpha, beta, gamma, one word per line, final newline, UTF-8 without BOM and native line endings. Examples are instructional; only fixed cases in the [M02 evidence scope](../../../docs/specs/pipelines-redirection-text/README.md) are tested by CI. No Git Bash, WSL or emulator certification.

POSIX: `LC_ALL=C sort records.txt`, `grep -c -Fx beta records.txt`, `LC_ALL=C sort records.txt | uniq`. CMD: `sort records.txt`, `find /c "beta" < records.txt` (count of lines containing the substring). PowerShell: `Get-Content -LiteralPath records.txt | Sort-Object`; `(Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`.

Create fields.txt with these three lines (header included), UTF-8 without BOM and native line endings:

```text
name,value
a,1
b,2
```

POSIX: `cut -d, -f1 fields.txt`. CMD: `for /f "tokens=1 delims=," %I in (fields.txt) do @echo %I`. PowerShell: `Import-Csv -LiteralPath fields.txt | ForEach-Object { $_.name }`.

Reuse contrast.txt from Filtering text. Compare matching-line counts:

POSIX: `grep -c -Fx beta contrast.txt`. CMD: `find /c "beta" < contrast.txt`. PowerShell: `(Get-Content -LiteralPath contrast.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`.

## Expected results

Sorted: alpha, beta, beta, gamma; beta count 2; unique after sort: alpha, beta, gamma. Text field projection (cut and FOR /F) returns name, a, b in order, including the header; Import-Csv treats the header as property names and returns a, b. For contrast.txt the exact-line counts are 2 in POSIX and PowerShell, while FIND /C returns 5 lines containing beta (betabeta counts as one line, not two occurrences).

## Common errors

Do not confuse sorting with deduplication or treat a delimiter example as a CSV parser. CMD substring count is not general full-line count.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Predict sorted records, count and unique records; compare the header-bearing text projection with the structured CSV property projection, and explain the two different contrast counts. Verify original bytes.

## Summary

Validate order, multiplicity, count and fields independently.

## Navigation

[Guide](../../../README.md) · [Previous: Filtering text](../filter-text/README.md) · [Next: Encoding and line endings](../encoding/README.md)
