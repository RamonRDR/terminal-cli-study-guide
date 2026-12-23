# Cross-Platform Health Check for PowerShell on Windows. Run it from the root that holds health.txt.
# It only reads. Exit status: 0 accepted report, 2 a required check failed, 9 unexpected failure.
$ErrorActionPreference = 'Stop'
trap { [Console]::Error.WriteLine('error=unexpected'); exit 9 }

function Stop-Check([string]$Name) { [Console]::Error.WriteLine('error=' + $Name); exit 2 }

if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) { Stop-Check 'os' }
$version = $PSVersionTable.PSVersion.ToString()

# Every match in PATH must be the known system file. No path is shown.
$trusted = Join-Path ([Environment]::SystemDirectory) 'cmd.exe'
$found = @(Get-Command cmd.exe -CommandType Application -All -ErrorAction SilentlyContinue)
if ($found.Count -eq 0) { Stop-Check 'tool' }
foreach ($tool in $found) { if ($tool.Source -ne $trusted) { Stop-Check 'tool' } }

if (-not (Test-Path -LiteralPath health.txt -PathType Leaf)) { Stop-Check 'read' }
$bytes = [IO.File]::ReadAllBytes((Get-Item -LiteralPath health.txt -Force).FullName)
if ([Text.Encoding]::ASCII.GetString($bytes) -cne 'READY') { Stop-Check 'read' }

'os=windows'
'shell=powershell ' + $version
'tool=OK'
'read=OK'
exit 0
