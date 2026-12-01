# Reading text

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Inspect text files and selected portions safely

## Prerequisites

[Pipelines and objects](../pipelines/README.md)

## Concepts

Text readers can display all or selected records; pagers are interactive. Decoding and tokenization may change presentation without changing source bytes.

## Examples

Use a new verified disposable M00 lab, no links/junctions or preexisting output. Create records.txt with beta, alpha, beta, gamma, one word per line, final newline, UTF-8 without BOM and native line endings. Examples are instructional; only fixed cases in the [M02 evidence scope](../../../docs/specs/pipelines-redirection-text/README.md) are tested by CI. No Git Bash, WSL or emulator certification.

POSIX: `cat records.txt`, `head -n 2 records.txt`, `tail -n 2 records.txt`. CMD: `type records.txt`; `for /f "usebackq skip=1 tokens=*" %I in ("records.txt") do @echo %I` (interactive CMD; batch uses doubled percent). PowerShell: `Get-Content -LiteralPath records.txt`, `Get-Content -LiteralPath records.txt -TotalCount 2`, `Get-Content -LiteralPath records.txt -Tail 2`. Optional less/more require manual exit.

## Expected results

Full read: four lines; first two beta and alpha; last two beta and gamma. CMD selection skips the first and returns alpha, beta, gamma.

## Common errors

FOR /F skips empty lines and tokenizes; Get-Content returns lines by default. Do not display binary files as text.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Compare full and partial output, then check that the source remains unchanged.

## Summary

Read only what is needed; distinguish text from bytes.

## Navigation

[Guide](../../../README.md) · [Previous: Pipelines and objects](../pipelines/README.md) · [Next: Filtering text](../filter-text/README.md)
