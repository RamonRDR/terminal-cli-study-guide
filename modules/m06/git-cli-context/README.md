# Git CLI context

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize optional Git workflow commands and refer to the independent Git guide

## Prerequisites

[Editor-integrated terminal](../editor-terminal/README.md)

## Concepts

Git is an optional CLI for version control. The shell supplies arguments and cwd; Git interprets repository context, working tree, index and local history. A terminal guide teaches invocation and inspection, while the independent Git Study Guide teaches Git itself.

## Examples

Documentary reference, not a required exercise: the commands below illustrate version, repository root, status and a local diff scoped to demo.txt. Do not execute them against this guide or an arbitrary repository. If Git is installed and you already have a verified disposable trusted repository with only fictional data and trusted configuration, consult the independent guide for manual practice. Otherwise read the example. The first option suppresses optional locks for status; diff disables external diff/text conversion and pager. These are not universal no-write guarantees.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md) · [Git Study Guide](https://github.com/RamonRDR/git-study-guide)

```text
git --version
git rev-parse --show-toplevel
git --no-optional-locks status --short
git --no-pager diff --no-ext-diff --no-textconv -- demo.txt
```

## Expected results

Version depends on installation; rev-parse identifies a root only inside a repository. A clean short status or an empty diff can be valid; outside a repository the context query fails. Git optional behavior is documentary here, no native M06 Git gate or execution credit.

## Common errors

Do not confuse shell cwd and repository root, empty diff and failed command, or local state and remote state. Status/diff do not teach staging or publishing. Do not assume aliases or Git configuration are safe in unknown repositories.

## Safety

No clone, fetch, push, remote access, credentials, configuration changes, hooks, staging, commit, reset or clean for this lesson. Use trusted executable/configuration or read only; do not share private paths or diffs.

## Guided activity

On paper label which command observes version, root, status and change. Explain how to identify wrong repository context before any modification. If Git is absent, complete the same activity without installation. Continue Git-specific study using the independent guide.

## Summary

Git is a specialized optional tool; identify context before invoking it and keep terminal learning independent.

## Navigation

[Guide](../../../README.md) · [Previous: Editor-integrated terminal](../editor-terminal/README.md) · [Next: Runtime CLI context](../runtime-cli/README.md)
