# File Inventory Reporter for PowerShell. Run it from the root that holds data.
# Exit status: 0 accepted report, 2 rejected inventory, 9 unexpected failure.
$ErrorActionPreference = 'Stop'
trap { [Console]::Error.WriteLine('error=unexpected'); exit 9 }

function Stop-Report { [Console]::Error.WriteLine('error=unexpected-inventory'); exit 2 }

$expected = @('data/a.txt|1', 'data/demo report.txt|3', 'count=2')

if (-not (Test-Path -LiteralPath data -PathType Container)) { Stop-Report }
$sizes = @{}
foreach ($item in @(Get-ChildItem -LiteralPath data -Force)) {
    if ($item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) { Stop-Report }
    $sizes['data/' + $item.Name] = $item.Length
}
# Sort-Object follows the culture; an ordinal sort gives the same order everywhere.
$names = [string[]]@($sizes.Keys)
[Array]::Sort($names, [StringComparer]::Ordinal)
$report = @(foreach ($name in $names) { $name + '|' + $sizes[$name] }) + ('count=' + $names.Count)

if (($report -join "`n") -cne ($expected -join "`n")) { Stop-Report }
$report
exit 0
