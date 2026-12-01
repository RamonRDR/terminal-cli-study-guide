# Redirection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Route output and distinguish append from overwrite

## Prerequisites

[Input and output streams](../streams/README.md)

## Concepts

Redirection creates a destination or connects streams. `>` truncates; `>>` appends. In CMD and POSIX, `2>` redirects stderr and `2>&1` joins it to the current stdout destination; order matters. PowerShell redirects its own streams and has version-dependent file encodings; POSIX-style stdin redirection is not supported.

## Examples

Use a new verified disposable M00 lab, no links/junctions or preexisting output. Create records.txt with beta, alpha, beta, gamma, one word per line, final newline, UTF-8 without BOM and native line endings. Examples are instructional; only fixed cases in the [M02 evidence scope](../../../docs/specs/pipelines-redirection-text/README.md) are tested by CI. No Git Bash, WSL or emulator certification.

Verify out.txt is absent. POSIX: `printf 'alpha\n' > out.txt`, then `printf 'beta\n' >> out.txt`. CMD: `echo alpha>out.txt`, then `echo beta>>out.txt`. PowerShell: `Write-Output 'alpha' > out.txt`, then `Write-Output 'beta' >> out.txt`. Repeat the first command on this disposable output only. For diagnostics in POSIX use `{ printf 'err\n' >&2; } 2> err.txt`; CMD `echo err>&2` demonstrates stderr, and PowerShell `Write-Error 'example' 2> err.txt` redirects its error stream (instructional).

## Expected results

After append, alpha and beta; after overwrite, alpha only. POSIX LF, CMD CRLF; PowerShell 5.1 normally writes UTF-16LE BOM and 7 UTF-8 without BOM.

## Common errors

Do not redirect into the input. CMD spaces before redirection can become output; appending to unrelated files may mix encodings.

## Safety

Verify absolute location, regular files and absent output destinations before creating anything. Never redirect to input, system or personal files; no elevation. Preserve source and separate sentinel.

Before the first write, verify the absolute lab path and that both out.txt and err.txt are absent (including hidden entries and dangling links). Before each append or repeat overwrite, inspect the destination again: it must be the expected regular file inside the lab, not a symlink, junction or hard link. On GNU/Linux, inspect link count with `stat -c %h -- out.txt`; on macOS use `stat -f %l out.txt`. Require 1. On Windows inspect reparse attributes/link type (CMD `dir /a:l`, PowerShell `Get-Item -LiteralPath out.txt -Force`); those checks alone do not exclude hard links. Where supported and permitted, `fsutil hardlink list out.txt` must list exactly the intended lab name. Apply the same checks to err.txt if it exists. Do not elevate or continue if identity/type/link count cannot be established. Matching bytes alone do not prove file identity. Inspect source and separate sentinel after each step. This is sequential verification in a disposable lab, not protection against concurrent replacement.

## Guided activity

Predict and inspect the three states of out.txt; verify source bytes did not change.

## Summary

Append and overwrite differ; verify destination and encoding.

## Navigation

[Guide](../../../README.md) · [Previous: Input and output streams](../streams/README.md) · [Next: Pipelines and objects](../pipelines/README.md)
