# Input and output streams

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish standard input, output and error

## Prerequisites

[Metadata and links](../../m01/metadata-links/README.md)

## Concepts

Native programs conventionally use stdin, stdout and stderr; POSIX descriptors 0, 1 and 2 identify them. CMD redirects native streams. PowerShell has a success object stream and additional error, warning, verbose, debug and information streams; object input is not native stdin. Exit status is separate from output.

## Examples

Use a new verified disposable M00 lab, no links/junctions or preexisting output. Create records.txt with beta, alpha, beta, gamma, one word per line, final newline, UTF-8 without BOM and native line endings. Examples are instructional; only fixed cases in the [M02 evidence scope](../../../docs/specs/pipelines-redirection-text/README.md) are tested by CI. No Git Bash, WSL or emulator certification.

POSIX: `cat < records.txt`; `printf 'out\n'; printf 'err\n' >&2`. CMD: `findstr /x /c:"alpha" < records.txt`; `echo out&echo err>&2`. PowerShell: `Get-Content -LiteralPath records.txt | Select-Object -First 1`; `Write-Output 'out'; [Console]::Error.WriteLine('err')`. Console.Error is native stderr, not an error record.

## Expected results

Input examples yield four records, alpha, and beta respectively. The stream examples emit out on stdout and err on stderr; display order is not guaranteed.

## Common errors

A diagnostic is not a nonzero exit status. PowerShell object input is not stdin.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Identify the input, output and diagnostic streams; explain how a successful command may emit stderr.

## Summary

Streams carry data and diagnostics separately; status reports success or failure.

## Navigation

[Guide](../../../README.md) · [Next: Redirection](../redirection/README.md)
