# Encoding and line endings

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize encoding and line-ending differences

## Prerequisites

[Sorting and transformation](../transform-text/README.md)

## Concepts

Encoding maps characters to bytes. ASCII is a UTF-8 subset; café includes a multibyte character. UTF-8 BOM is EF BB BF, LF 0A, CRLF 0D 0A. PowerShell 5.1 and 7 file defaults differ. Display is not byte evidence.

## Examples

Use a new verified disposable M00 lab, no links/junctions or preexisting output. Create records.txt with beta, alpha, beta, gamma, one word per line, final newline, UTF-8 without BOM and native line endings. Examples are instructional; only fixed cases in the [M02 evidence scope](../../../docs/specs/pipelines-redirection-text/README.md) are tested by CI. No Git Bash, WSL or emulator certification.

Use an editor with explicit encoding/line endings: create utf8.txt containing café and LF, utf8-copy.txt identical, bom.txt with UTF-8 BOM and LF, crlf.txt without BOM and CRLF. POSIX `od -An -tx1 -v utf8.txt`; `cmp -s utf8.txt utf8-copy.txt`; compare bom.txt and crlf.txt separately. CMD `fc /b utf8.txt utf8-copy.txt`; compare variants. PowerShell `[BitConverter]::ToString([IO.File]::ReadAllBytes((Get-Item -LiteralPath utf8.txt).FullName))`; repeat for variants; `Get-Content -Encoding UTF8 -LiteralPath utf8.txt`.

## Expected results

UTF-8 LF is 63 61 66 C3 A9 0A; BOM adds EF BB BF; CRLF replaces final 0A with 0D 0A. Identical copies match; other variants differ. cmp and fc return 1 for those differences.

## Common errors

Never strip CR/LF or decode blindly before byte comparison. Do not rely on echo for Unicode fixtures.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

## Guided activity

Compare all three variants and explain why visual equality is not byte equality.

## Summary

Choose encoding explicitly and compare raw bytes separately from decoded text.

## Navigation

[Guide](../../../README.md) · [Previous: Sorting and transformation](../transform-text/README.md)
