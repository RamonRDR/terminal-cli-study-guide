# Command anatomy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish command names, arguments and options

## Prerequisites

[Terminal setup](../terminal-setup/README.md)

## Concepts

A command consists of a name and zero or more arguments. Options change behavior; a parameter may accept a value. Syntax is program-specific: POSIX-style tools often use short options with a hyphen, PowerShell cmdlets use named parameters, CMD built-ins often use slash switches. The shell parses the command line before the program handles its arguments. Aliases and built-ins may behave differently from similarly named executables.

## Examples

CMD: `echo hello world` (built-in, text). PowerShell: `Write-Output -InputObject 'hello world'` (named parameter and a single string). Bash/Zsh: `printf '%s\n' 'hello world'` (format argument and one data argument). `dir /b` is a CMD example of a switch; `ls -a` is a POSIX-style example, not an equivalent listing.

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

The three output examples should display hello world. A listing depends on the directory and options. PowerShell may send objects through pipelines rather than text.

## Common errors

Confusing arguments with options or assuming `ls` in PowerShell equals Unix ls can change behavior. An unquoted space may split an argument.

## Safety

Read native help before using options that modify files. Prefer harmless inspection in this module.

## Guided activity

Identify the name, option/parameter and data in each example. Change only the greeting to `hello student` and predict the result.

## Summary

Interpret commands by intent, shell parsing and program-specific argument rules, not by similar names.

## Navigation

[Guide](../../../README.md) · [Previous: Terminal setup](../terminal-setup/README.md) · [Next: Help and discovery](../help-discovery/README.md)
