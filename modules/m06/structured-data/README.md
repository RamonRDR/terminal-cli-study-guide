# Structured data at the CLI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize JSON and CSV handling differences between shells

## Prerequisites

[Local application lifecycle](../local-app/README.md)

## Concepts

JSON represents structured values; CSV represents tabular records with delimiter, quoting and encoding rules. A comma inside a quoted CSV field is data, not a column boundary. Bash/Zsh and CMD can transport text but do not provide a full native JSON/CSV parser. PowerShell has structured cmdlets that produce objects.

## Examples

Prepare a verified private empty workspace, manually create two new regular ASCII files demo.json and demo.csv exactly as shown (one final newline each; LF or CRLF, no BOM). Inspect paths and ownership, verify trusted cat or PowerShell cmdlets, use matching read-only shell example. The first two blocks are data, not commands. JSON and CSV intentionally use different name values; compare each against its own expected record. No parser installation, no jq requirement.

[M06 specification](../../../docs/specs/developer-tools-professional-cli/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

```json
{"name":"demo report","count":2}
```

```csv
name,count
"demo, report",2
```

```bash
cat './demo.json'
cat './demo.csv'
```

```batch
type "demo.json"
type "demo.csv"
```

```powershell
$j = Get-Content -LiteralPath './demo.json' -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
$c = @(Import-Csv -LiteralPath './demo.csv' -ErrorAction Stop)
$j.name
$j.count
$c[0].name
$c[0].count
```

## Expected results

Text shells display the original records, not parsed fields. PowerShell should emit demo report, 2, demo, report (one name containing comma), 2 as four logical outputs; JSON count is numeric while imported CSV count is text. A malformed/incorrect record must be detected by the appropriate parser or an independent semantic check; a parser accepting a value does not prove its intended schema. S4 will compare fixed data with independent Python stdlib oracle and repeatability; no learner Python dependency.

## Common errors

Do not split CSV on every comma, parse arbitrary JSON with grep/findstr, mistake display formatting for a value or assume all parsers reject identical malformed input. Do not compare raw CRLF and LF as if they always represented different records.

## Safety

Treat input as data, never as shell commands. No eval, expression evaluation of data, untrusted spreadsheet formula execution, external tools installation or secret data. Use owned fixtures, read-only operation, reject unexpected structure and preserve inventory.

## Guided activity

On paper identify name/count in each record. Repeat the corresponding read twice with identical inputs; compare logical observations and inventory. As a negative review, consider JSON missing count or CSV with extra field; distinguish syntactic validity from semantic mismatch. No need to edit fixtures or install parser.

## Summary

Transport, parsing and semantic validation are separate; preserve quoting, encoding and explicit evidence boundaries.

## Navigation

[Guide](../../../README.md) · [Previous: Local application lifecycle](../local-app/README.md) · [Next: Reproducible CLI workflows](../reproducibility/README.md)
