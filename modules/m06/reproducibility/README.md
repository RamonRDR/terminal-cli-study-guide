# Reproducible CLI workflows

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Record inputs, versions, outputs and repeatable steps

## Prerequisites

[Structured data at the CLI](../structured-data/README.md)

## Concepts

A reproducible workflow records the intent, sanitized inputs, runtime/shell version, cwd context, operation, expected result, status and effects. Repeatability requires comparing observations under the same assumptions, not merely running twice. A record is evidence only when based on an actual observed run.

## Examples

Use a new verified private workspace and prepare only demo report.txt with one ASCII line ready and final newline, as in workspace organization. Verify trusted read tools and inventory; execute the matching read-only block twice in the dedicated shell. The final text block is an illustrative record to fill after observing, not evidence already obtained. Record shell version separately, no private paths.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```bash
cat './demo report.txt'
printf 'status=%s\n' "$?"
```

In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

```batch
set "ERRORLEVEL="
type "demo report.txt"
echo status=%ERRORLEVEL%
```

```powershell
try {
    Get-Content -LiteralPath './demo report.txt' -ErrorAction Stop
    'status=ok'
} catch {
    'status=failed'
}
```

```text
input=demo report.txt
expected=ready
observed=ready
status=ok
repeat=2
effect=read-only
```

## Expected results

Both reads should produce ready and successful status (native zero for Bash/Zsh and CMD, explicit ok for PowerShell). Record logical lines and unchanged owned fixture/inventory; platform newlines may differ. If either read fails, the workflow is not reproduced. S4 will provide representative repeated structured-data evidence with independent semantic validation.

## Common errors

Do not copy expected results into observed fields without running, compare elapsed time as if it were exact output, or count a version probe as a successful workflow. Do not claim byte equality from logical text alone.

## Safety

Do not record full environment, absolute private paths, secrets or raw personal logs. No mutation, installation or arbitrary commands. Stop if fixture identity/content or assumptions differ; verify inventory before/after, cleanup only known owned state.

## Guided activity

Fill two observation records with version, expected and observed output, explicit status and effects. If unavailable, mark not executed and compare the proposed contract on paper. Explain how missing input or unexpected mutation invalidates reproducibility.

## Summary

Repeat the same contract with observed evidence; a reproducible workflow is transparent about assumptions and effects.

## Navigation

[Guide](../../../README.md) · [Previous: Structured data at the CLI](../structured-data/README.md) · [Next: Professional CLI practices](../professional-practice/README.md)
