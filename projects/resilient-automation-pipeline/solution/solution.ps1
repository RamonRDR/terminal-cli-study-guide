# Resilient Automation Pipeline for PowerShell. Run it from the root that holds orders.txt.
# Argument: normal (default) or inject, which fails after staging.
# Exit status: 0 published or unchanged, 2 rejected, 7 injected failure, 9 unexpected failure.
param([string]$Mode = 'normal')
$ErrorActionPreference = 'Stop'
$script:ownsStage = $false
trap {
    if ($script:ownsStage) { Remove-Item -LiteralPath stage.txt -ErrorAction SilentlyContinue }
    [Console]::Error.WriteLine('error=unexpected')
    exit 9
}

function Stop-Pipeline([string]$Reason) { [Console]::Error.WriteLine('error=' + $Reason); exit 2 }

# The expected record is written here by hand, not taken from the calculation.
function Test-ExactRecord([string]$Name) {
    if (-not (Test-Path -LiteralPath $Name -PathType Leaf)) { return $false }
    $bytes = [IO.File]::ReadAllBytes((Get-Item -LiteralPath $Name -Force).FullName)
    return [Text.Encoding]::ASCII.GetString($bytes) -ceq "total=5`n"
}

if (@('normal', 'inject') -cnotcontains $Mode) { Stop-Pipeline 'mode' }

# 1. Validate the input and calculate the total.
if (-not (Test-Path -LiteralPath orders.txt -PathType Leaf)) { Stop-Pipeline 'input' }
$text = [string](Get-Content -LiteralPath orders.txt -Raw)
if ($text -cnotmatch '\A([AB])\|([0-9])\r?\n([AB])\|([0-9])\r?\n\z') { Stop-Pipeline 'input' }
if ($Matches[1] -ceq $Matches[3]) { Stop-Pipeline 'input' }
$total = [int]$Matches[2] + [int]$Matches[4]
if ($total -ne 5) { Stop-Pipeline 'total' }

# 2. Look at what is already there before any write.
if (Test-Path -LiteralPath stage.txt) { Stop-Pipeline 'stage-exists' }
if (Test-Path -LiteralPath result.txt) {
    if (-not (Test-ExactRecord 'result.txt')) { Stop-Pipeline 'result-conflict' }
    if ($Mode -ceq 'normal') { 'unchanged'; exit 0 }
}

# 3. Stage with exclusive creation and verify the staged bytes.
$target = Join-Path (Get-Location).ProviderPath 'stage.txt'
$bytes = [Text.Encoding]::ASCII.GetBytes("total=$total`n")
$stream = [IO.File]::Open($target, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
$script:ownsStage = $true
try { $stream.Write($bytes, 0, $bytes.Length) } finally { $stream.Dispose() }
if (-not (Test-ExactRecord 'stage.txt')) { throw 'staged bytes differ' }
if ($Mode -ceq 'inject') {
    Remove-Item -LiteralPath stage.txt
    [Console]::Error.WriteLine('error=injected')
    exit 7
}

# 4. Publish by rename and verify the final bytes. Move-Item does not replace a file.
Move-Item -LiteralPath stage.txt -Destination result.txt
$script:ownsStage = $false
if (-not (Test-ExactRecord 'result.txt')) { throw 'published bytes differ' }
'published'
exit 0
