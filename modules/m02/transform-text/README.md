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

POSIX: `LC_ALL=C sort records.txt`, `grep -c -Fx beta records.txt`, `LC_ALL=C sort records.txt | uniq`. CMD: `sort records.txt`, `find /c "beta" < records.txt` (substring count for this fixture). PowerShell: `Get-Content -LiteralPath records.txt | Sort-Object`; `(Get-Content -LiteralPath records.txt | Where-Object { $_ -ceq 'beta' } | Measure-Object).Count`. Optional fields.txt with a,1 and b,2 on separate lines: `cut -d, -f1 fields.txt` in POSIX; `Get-ChildItem -LiteralPath . -File | Select-Object Name` projects properties in PowerShell.

## Expected results

Sorted: alpha, beta, beta, gamma; beta count 2; unique after sort: alpha, beta, gamma. Field example returns a and b.

## Common errors

Do not confuse sorting with deduplication or treat a delimiter example as a CSV parser. CMD substring count is not general full-line count.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Predict sorted records, counts and unique records; verify original bytes.

## Summary

Validate order, multiplicity, count and fields independently.

## Navigation

[Guide](../../../README.md) · [Previous: Filtering text](../filter-text/README.md) · [Next: Encoding and line endings](../encoding/README.md)
