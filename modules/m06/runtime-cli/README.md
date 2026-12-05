# Runtime CLI context

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify runtime entry points and version-dependent invocation

## Prerequisites

[Git CLI context](../git-cli-context/README.md)

## Concepts

A runtime executes a language program; the shell selects the executable, passes arguments and observes exit status. Entry points differ by platform and installation; python, python3 and the Windows launcher py are not interchangeable guarantees. Node.js and npm are distinct: runtime versus package tool.

## Examples

Documentary examples only: the first lines illustrate version queries, the second fixed inline programs print one line without application dependencies. Names shown are illustrative, not trusted absolute paths; do not run them by copying. If an optional runtime is already installed and independently verified, consult its version-specific documentation, use the verified absolute executable and a private isolated session; otherwise compare the examples on paper. Python flags here illustrate isolation/no site imports/no bytecode writes, not a security sandbox. No npm or package commands.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```text
python --version
node --version
```

```text
python -I -S -B -c "print('ready')"
node -e "console.log('ready')"
```

## Expected results

Version queries should report installed versions if the entry point exists and is trusted; fixed programs intend one line ready and zero exit status. A missing runtime is not a failed learner prerequisite. S1 covers representative tool resolution, not all language runtime commands. No Python or Node.js native certification in M06 is implied.

## Common errors

Do not assume python is Python 3, a launcher is the interpreter, or npm is Node.js. Do not infer version support from executable names, or run inline code from external input.

## Safety

Never install a missing runtime or dependency for this lesson, run untrusted scripts, use package registries, change environment configuration or publish absolute private paths. Keep examples documentary unless local prerequisites are independently verified; do not use eval or arbitrary code.

## Guided activity

Write a contract for one optional runtime: entry point, version query, fixed arguments, expected output/status and missing-tool alternative. If absent, complete on paper. Identify which part belongs to shell and which to runtime.

## Summary

Runtime availability is optional; verify the entry point and invocation contract instead of assuming a shared syntax.

## Navigation

[Guide](../../../README.md) · [Previous: Git CLI context](../git-cli-context/README.md) · [Next: Local application lifecycle](../local-app/README.md)
