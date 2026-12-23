# Environment Inspector for PowerShell. It reads two names and never lists the environment.
# Exit status: 0 accepted report, 2 required mode missing or invalid.
if ($env:M07_MODE -cne 'demo') {
    # The rejected value is not shown: it could be private.
    [Console]::Error.WriteLine('error=mode-missing-or-invalid')
    exit 2
}
$region = 'ABSENT'
if (Test-Path -LiteralPath Env:M07_REGION) { $region = 'PRESENT' }

'M07_MODE=' + $env:M07_MODE
'M07_REGION=' + $region
exit 0
