# Terminal setup

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Open and identify local terminals including VS Code and Windows Terminal

## Prerequisites

[Choosing a shell](../shell-selection/README.md)

## Concepts

On Windows, open Command Prompt or PowerShell from Start, or choose an installed profile in Windows Terminal. On Linux use the distribution's terminal application; on macOS open Terminal. In VS Code, Terminal > New Terminal opens the integrated terminal; the profile picker selects installed shells. A profile defines launch settings, not a new language. New terminals may start in the current project directory.

## Examples

CMD: `cd` displays the current directory, `cls` clears the screen. PowerShell: `Get-Location`, `Clear-Host`. Bash/Zsh: `pwd`, `clear` (requires a suitable terminal and TERM). Use the version probes from the previous lesson.

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

The location is a directory path; screen clearing changes display, not files or command history. IDE terminals may open in a workspace instead of the home directory.

## Common errors

Using the wrong profile or assuming the working directory is home leads to confusing paths. A clear command may fail in a noninteractive environment.

## Safety

Do not modify startup files or install extensions. Avoid opening a terminal as administrator. Check the working directory before running a command that affects files.

## Guided activity

Open a native or integrated terminal, identify the profile, print the current location, then clear the display. Confirm the directory did not change.

## Summary

Terminal setup means selecting a known profile and confirming its shell and working location.

## Navigation

[Guide](../../../README.md) · [Previous: Choosing a shell](../shell-selection/README.md) · [Next: Command anatomy](../command-anatomy/README.md)
