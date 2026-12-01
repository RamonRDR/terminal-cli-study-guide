# Paths and locations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish relative and absolute paths across platforms

## Prerequisites

[Safe practice workspace](../../m00/safe-workspace/README.md)

## Concepts

An absolute path starts at a filesystem root; a relative path is interpreted from the current location. On Windows, a drive-rooted path such as `C:\Users\student\lab` differs from a drive-relative path such as `C:lab`. Linux and macOS use a root slash, for example `/home/student/lab` or `/Users/student/lab`. The dot names the current directory and two dots the parent; neither guarantees confinement. Quote paths containing spaces. PowerShell also has providers that are not filesystems; stay on the filesystem.

## Examples

In a new empty M00 practice folder, inspect its absolute location. Compare a hypothetical child named `notes.txt` with its full path. These commands only display the location.

CMD: `cd`.

Windows PowerShell 5.1 / PowerShell 7: `Get-Location`.

Bash / Zsh: `pwd -P`.

Use only a new, verified, disposable M00 sandbox with fictional files. Verify the absolute location before every mutation; no elevation. The examples are instructional; only fixed cases in the [M01 evidence scope](../../../docs/specs/filesystem-navigation/README.md) are tested by CI. Git Bash, WSL and terminal emulators are not certified.

## Expected results

The output names the current absolute filesystem directory; separators and drive letters vary. A relative filename alone does not identify a unique file.

## Common errors

A drive-relative Windows path is not drive-rooted; tilde expansion is shell-specific. Case sensitivity varies by filesystem and configuration, not simply by OS.

## Safety

Do not guess a root or rely on string prefixes to decide whether a path is safe. Resolve and inspect the intended location; do not traverse links or junctions.

## Guided activity

Write down the absolute sandbox path, then the relative names of two fictional children. Explain how each would resolve after changing directories.

## Summary

Absolute and relative paths express different starting points; always verify the current location.

## Navigation

[Guide](../../../README.md) · [Next: Directory navigation](../navigation/README.md)
