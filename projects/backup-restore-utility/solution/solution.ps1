# Backup & Restore Utility for PowerShell. Run it from the root that holds source.
# Exit status: 0 restored or already verified, 2 rejected, 9 unexpected failure.
$ErrorActionPreference = 'Stop'
trap { [Console]::Error.WriteLine('error=unexpected'); exit 9 }
$fixture = @{ 'a.txt' = 'ABC'; 'demo report.txt' = 'READY' }

function Stop-Utility([string]$Reason) { [Console]::Error.WriteLine('error=' + $Reason); exit 2 }

function Test-Link($Item) { [bool]($Item.Attributes -band [IO.FileAttributes]::ReparsePoint) }

# True only for a real directory with exactly the two files and their exact bytes.
function Test-Verified([string]$Directory) {
    if (-not (Test-Path -LiteralPath $Directory -PathType Container)) { return $false }
    if (Test-Link (Get-Item -LiteralPath $Directory -Force)) { return $false }
    $items = @(Get-ChildItem -LiteralPath $Directory -Force)
    if ($items.Count -ne 2) { return $false }
    foreach ($item in $items) {
        if ($item.PSIsContainer -or (Test-Link $item)) { return $false }
        if (@($fixture.Keys) -cnotcontains $item.Name) { return $false }
        $text = [Text.Encoding]::ASCII.GetString([IO.File]::ReadAllBytes($item.FullName))
        if ($text -cne $fixture[$item.Name]) { return $false }
    }
    return $true
}

function Copy-Pair([string]$From, [string]$To) {
    $null = New-Item -ItemType Directory -Path $To
    foreach ($name in $fixture.Keys) { Copy-Item -LiteralPath "$From/$name" -Destination "$To/$name" }
}

# Check everything before the first write.
$hasBackup = Test-Path -LiteralPath backup
$hasRestored = Test-Path -LiteralPath restored
if (-not (Test-Verified 'source')) { Stop-Utility 'source' }
if ($hasBackup -and -not (Test-Verified 'backup')) { Stop-Utility 'backup' }
if ($hasRestored -and -not (Test-Verified 'restored')) { Stop-Utility 'restored' }
if ($hasRestored -and -not $hasBackup) { Stop-Utility 'backup-missing' }

if ($hasRestored) { 'already-verified'; exit 0 }
if (-not $hasBackup) {
    Copy-Pair 'source' 'backup'
    if (-not (Test-Verified 'backup')) { exit 9 }
}
Copy-Pair 'backup' 'restored'
if (-not (Test-Verified 'restored') -or -not (Test-Verified 'source')) { exit 9 }
'restored'
exit 0
