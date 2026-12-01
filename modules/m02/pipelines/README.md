# Pipelines and objects

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare text pipelines and PowerShell object pipelines

## Prerequisites

[Redirection](../redirection/README.md)

## Concepts

A native pipe connects stdout to stdin. PowerShell cmdlets pass objects with properties; display formatting is not the object itself. Native programs may still exchange bytes/text. Last-stage exit status does not prove upstream success.

## Examples

Use a new verified disposable M00 lab, no links/junctions or preexisting output. Create records.txt with beta, alpha, beta, gamma, one word per line, final newline, UTF-8 without BOM and native line endings. Examples are instructional; only fixed cases in the [M02 evidence scope](../../../docs/specs/pipelines-redirection-text/README.md) are tested by CI. No Git Bash, WSL or emulator certification.

POSIX: `cat records.txt | grep -Fx beta`. CMD: `type records.txt | findstr /x /c:"beta"`. PowerShell: `Get-ChildItem -LiteralPath . -File | Where-Object { $_.Name -eq 'records.txt' } | ForEach-Object { $_.Name }`. Replace beta or records.txt with absent in the filter for a second test.

## Expected results

Text results are beta twice; object result is records.txt once. Native no-match status is 1; an empty object result can be successful.

## Common errors

Do not insert Format-Table before object filtering; do not infer all stages succeeded from the last status.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Trace producer, consumer, input type and output; interpret an empty result.

## Summary

Pipelines connect stages; select operations based on data type.

## Navigation

[Guide](../../../README.md) · [Previous: Redirection](../redirection/README.md) · [Next: Reading text](../read-text/README.md)
