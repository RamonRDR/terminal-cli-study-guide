# Help and discovery

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find native help and identify available commands

## Prerequisites

[Command anatomy](../command-anatomy/README.md)

## Concepts

Native help is more reliable than guessing flags. CMD has built-in help; PowerShell can inspect command types and parameters; Bash and Zsh provide command discovery and manual pages. PATH search differs from shell resolution (aliases, functions and built-ins can take precedence). `where.exe` locates files on Windows, not every internal command. GNU and BSD tools may have different options.

## Examples

CMD: `help echo`, `where cmd.exe`. PowerShell: `Get-Command Write-Output`, `Get-Help Write-Output`. Bash: `command -v printf`, `type printf`, `help printf`. Zsh: `command -v printf`, `type printf`; `man zshbuiltins` when installed. `man` may open a pager; press q to leave it.

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

Help wording, language and paths vary. Discovery may return a built-in name rather than an absolute path; Get-Command provides command type. Manual pages may be missing.

## Common errors

`where echo` need not find CMD's built-in echo; Bash's `help` is not a general Zsh help command. PowerShell help may be incomplete locally.

## Safety

Use read-only help; no mandatory downloads or execution of copied internet examples.

## Guided activity

Pick an output command in your shell. Find its type and help; write down one supported argument and how you confirmed it.

## Summary

Discover what a command resolves to before selecting syntax; help is environment-specific.

## Navigation

[Guide](../../../README.md) · [Previous: Command anatomy](../command-anatomy/README.md) · [Next: Quoting and escaping](../quoting-escaping/README.md)
