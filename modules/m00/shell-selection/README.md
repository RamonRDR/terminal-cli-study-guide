# Choosing a shell

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify CMD, Windows PowerShell 5.1, PowerShell 7, Bash and Zsh environments, distinguishing Git Bash and WSL as environments rather than assuming tested compatibility

## Prerequisites

[Terminal, shell and CLI](../terminal-concepts/README.md)

## Concepts

CMD is the legacy Windows command interpreter; Windows PowerShell 5.1 uses .NET Framework, while PowerShell 7 uses modern .NET and is cross-platform. Bash is common on Linux; Zsh is the default interactive shell on recent macOS installations. Git Bash provides a Bash-based environment with bundled tools on Windows, not a native Linux system. WSL runs a Linux environment on Windows; a distribution and shell must be identified separately. Choose the shell used by your task, not merely the terminal application.

## Examples

CMD: `ver` (Windows build, not an independent shell version). PowerShell: `$PSVersionTable.PSVersion`. Bash: `bash --version`. Zsh: `zsh --version`. In Git Bash or WSL, identify the environment first and check the actual executable and version; do not infer compatibility from the name.

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

Version output varies. PowerShell 5.1 and 7 can coexist; an installed Bash version may differ from the interactive shell. Git Bash/WSL are not certified by the native runner smoke tests.

## Common errors

Assuming CMD understands PowerShell cmdlets, or that every Bash environment has GNU utilities, causes failures. A shell path in a profile may be stale.

## Safety

Do not install software, change default shell or elevate privileges just to complete this lesson. Use a shell already available.

## Guided activity

Record OS, terminal application, shell and version/build. Explain which shell you would choose for a PowerShell script and a Bash script, and why.

## Summary

Choose by required syntax and available tools; record the actual environment before testing compatibility.

## Navigation

[Guide](../../../README.md) · [Previous: Terminal, shell and CLI](../terminal-concepts/README.md) · [Next: Terminal setup](../terminal-setup/README.md)
