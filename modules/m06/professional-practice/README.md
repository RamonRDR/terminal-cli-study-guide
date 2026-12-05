# Professional CLI practices

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review a local workflow for safety, clarity and verification

## Prerequisites

[Reproducible CLI workflows](../reproducibility/README.md)

## Concepts

Professional CLI practice combines predictable intent, least privilege, explicit verification and reproducible documentation. A good review distinguishes intended effect from actual evidence and explains failure handling. A successful command is not permission to change a shared environment.

## Examples

Documentary checklist for a read-only fictional workflow; the block is a proposed contract, not a script. Review tool identity, cwd, trusted inputs, quoting, exact expected result, explicit failure status, bounded execution and owned cleanup before a command is run. Compare it to the earlier M06 activities. No installation or execution required.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```text
intent=inspect fictional report
input=demo report.txt
expected=ready
effect=read-only
missing-input=stop
cleanup=owned workspace only
evidence=manual or unverified
```

## Expected results

A reviewer can identify the owned fixture, read-only effect, expected result, stop condition and cleanup scope without knowing private paths. Missing evidence stays unverified. Future S1–S4 cover representative operations, not every professional tool or practice.

## Common errors

Do not label a manual example native-certified, treat a green status as approval, hide a failed command, skip cleanup or assume one OS/shell proves another. Do not mix planned slots with actual invocations.

## Safety

Use least privilege and explicit scope; no elevation, arbitrary code, external network, real credentials, global configuration changes, broad deletion or persistent services. Escalate an unsafe/unknown state instead of improvising. Keep approved limitations and unverified contexts visible.

## Guided activity

Review the proposed contract against five questions: trusted tool, correct workspace, explicit expected output/status, failure and cleanup, evidence class. Mark each as verified, manual/documentary or unverified, with a reason. Explain why a change in input or identity requires a new check. Do not claim actual execution if only reading.

## Summary

Professional CLI work is a verifiable contract: intent, prerequisites, effects, evidence and safe failure.

## Navigation

[Guide](../../../README.md) · [Previous: Reproducible CLI workflows](../reproducibility/README.md)
