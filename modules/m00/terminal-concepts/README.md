# Terminal, shell and CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish OS, shell, CLI, console and emulator

## Prerequisites

None; an available terminal is sufficient.

## Concepts

A terminal is the text interface through which you interact; an emulator such as Windows Terminal or a Linux terminal application provides that interface in a window. A console is a system-provided interaction interface (historically physical); a shell interprets commands. A CLI is a program's command-oriented interface. The operating system manages processes and files. A terminal can host several shells; Git is a CLI, not a shell. A prompt is printed by the shell and is not part of the command.

## Examples

Inspect the prompt; then use `echo hello` in CMD, `Write-Output 'hello'` in PowerShell, or `printf '%s\n' hello` in Bash/Zsh. Do not type the prompt characters.

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

Each example should print hello on its own line. Prompt appearance depends on configuration; it does not identify the OS reliably.

## Common errors

Typing a displayed prompt as part of the command produces an error. A terminal window alone does not tell you which shell is running.

## Safety

Use the standard user account. These examples only print text; do not paste unfamiliar commands.

## Guided activity

Open a terminal, identify the application, shell, OS and one CLI. Print hello in your shell; explain which component interpreted the instruction.

## Summary

A terminal hosts interaction, a shell interprets commands, a CLI exposes operations, and an OS supplies the underlying resources.

## Navigation

[Guide](../../../README.md) · [Next: Choosing a shell](../shell-selection/README.md)
