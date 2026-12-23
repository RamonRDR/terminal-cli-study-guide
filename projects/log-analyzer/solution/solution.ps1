# Log Analyzer for PowerShell. Run it from the root that holds events.log.
# Exit status: 0 accepted summary, 2 rejected log, 9 unexpected failure.
$ErrorActionPreference = 'Stop'
trap { [Console]::Error.WriteLine('error=unexpected'); exit 9 }

function Stop-Analysis([string]$Reason) { [Console]::Error.WriteLine('error=' + $Reason); exit 2 }

$expected = @('INFO=2', 'WARN=1', 'ERROR=1')

if (-not (Test-Path -LiteralPath events.log -PathType Leaf)) { Stop-Analysis 'input' }
$text = [string](Get-Content -LiteralPath events.log -Raw)
# One pattern covers the whole file, so a blank line or a missing last newline also fails.
if ($text -cnotmatch '\A((INFO|WARN|ERROR)\|[a-z_]+\r?\n)+\z') { Stop-Analysis 'syntax' }

$total = @{ INFO = 0; WARN = 0; ERROR = 0 }
foreach ($line in @(Get-Content -LiteralPath events.log)) { $total[$line.Split('|')[0]]++ }
$summary = @(foreach ($level in @('INFO', 'WARN', 'ERROR')) { $level + '=' + $total[$level] })

if (($summary -join "`n") -cne ($expected -join "`n")) { Stop-Analysis 'semantic' }
$summary
exit 0
