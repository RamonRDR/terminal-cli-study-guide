# Safe practice workspace

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Prepare a disposable workspace and verify its boundaries

## Prerequisites

[Exit status](../exit-status/README.md)

## Concepts

A disposable workspace separates exercises from personal and production files. Choose a new empty folder inside your own home directory using the file manager, with a unique name such as cli-study-sandbox-01 (choose another name if it exists). Use only fictional data. Verify the full path, confirm the folder is empty, and stay inside it. Do not follow symlinks or junctions into other folders.

## Examples

Open the new folder in your shell, using an absolute quoted path you have verified. CMD: `cd /d "C:\path\to\cli-study-sandbox-01"` then `cd` and `dir /a`. PowerShell: `Set-Location -LiteralPath 'C:\path\to\cli-study-sandbox-01'`, `Get-Location`, `Get-ChildItem -Force`. Bash/Zsh: `cd '/path/to/cli-study-sandbox-01'`, `pwd -P`, `ls -a`. Replace illustrative paths with your own exact path.

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

The location should resolve to the new folder. Listing should show no personal files; Bash/Zsh may show dot entries. If a command fails or the path differs, stop. No deletion is required.

## Common errors

Relative paths, hidden files or links can hide the real target. A failed cd may leave the previous working directory active. Verify location after changing it.

## Safety

Never use root/administrator, real credentials, production folders, recursive deletion or wildcard cleanup. Close the terminal and leave the sandbox for later; if cleanup is desired, inspect and remove only the empty folder through the file manager.

## Guided activity

Create the folder using the file manager; navigate and verify its absolute location and empty contents. Create a fictional note through the editor, confirm it is inside the workspace, then close the terminal.

## Summary

Verify boundaries before every file-changing task. Prefer disposable data and least privilege; a failed navigation is a stop signal.

## Navigation

[Guide](../../../README.md) · [Previous: Exit status](../exit-status/README.md)
