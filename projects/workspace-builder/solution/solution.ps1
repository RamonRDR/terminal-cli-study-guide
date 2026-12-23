# Workspace Builder for Windows PowerShell 5.1 and PowerShell 7. Run it from the workspace root.
# Exit status: 0 created or unchanged, 2 conflict, 9 unexpected failure.
$ErrorActionPreference = 'Stop'
trap { [Console]::Error.WriteLine('error=unexpected'); exit 9 }
$report = 'input/demo report.txt'

function Get-Entry([string]$Directory) { Get-ChildItem -LiteralPath $Directory -Force }

function Test-Link($Item) { [bool]($Item.Attributes -band [IO.FileAttributes]::ReparsePoint) }

function Test-ExactWorkspace {
    $root = @(Get-Entry '.')
    if ($root.Count -ne 3) { return $false }
    foreach ($item in $root) {
        if (-not $item.PSIsContainer -or (Test-Link $item)) { return $false }
        if (@('input', 'output', 'logs') -cnotcontains $item.Name) { return $false }
    }
    if (@(Get-Entry 'output').Count -ne 0 -or @(Get-Entry 'logs').Count -ne 0) { return $false }
    $files = @(Get-Entry 'input')
    if ($files.Count -ne 1) { return $false }
    if ($files[0].PSIsContainer -or (Test-Link $files[0])) { return $false }
    if ($files[0].Name -cne 'demo report.txt') { return $false }
    $bytes = [IO.File]::ReadAllBytes($files[0].FullName)
    return [Text.Encoding]::ASCII.GetString($bytes) -ceq 'READY'
}

if (Test-ExactWorkspace) { 'unchanged'; exit 0 }
if (@(Get-Entry '.').Count -ne 0) { [Console]::Error.WriteLine('error=conflict'); exit 2 }

foreach ($name in @('input', 'output', 'logs')) { $null = New-Item -ItemType Directory -Path $name }
# CreateNew fails if the file already exists. ASCII writes no byte order mark.
$target = Join-Path (Get-Location).ProviderPath $report
$bytes = [Text.Encoding]::ASCII.GetBytes('READY')
$stream = [IO.File]::Open($target, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
try { $stream.Write($bytes, 0, $bytes.Length) } finally { $stream.Dispose() }
if (-not (Test-ExactWorkspace)) { exit 9 }
'created'
exit 0
