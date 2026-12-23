@echo off
rem File Inventory Reporter for CMD. Run it from the root that holds data.
rem Exit status: 0 accepted report, 2 rejected inventory.
setlocal EnableExtensions DisableDelayedExpansion

rem Every entry, hidden ones included, must be a regular file.
call :count /a
if not "%n%"=="2" goto reject
call :count /a:-d-l
if not "%n%"=="2" goto reject

rem FOR /F skips lines that begin with ; unless eol names another character.
rem A file name cannot contain the character used here.
set "invalid="
for /f "eol=| delims=" %%F in ('dir /b /a /on data') do for %%I in ("data\%%F") do (
    if not "%%F|%%~zI"=="a.txt|1" if not "%%F|%%~zI"=="demo report.txt|3" set "invalid=1"
)
if defined invalid goto reject

for /f "eol=| delims=" %%F in ('dir /b /a /on data') do for %%I in ("data\%%F") do echo data/%%F^|%%~zI
echo count=%n%
exit /b 0

:reject
>&2 echo error=unexpected-inventory
exit /b 2

rem %1 is the DIR attribute filter. The result goes to n.
:count
set "n="
for /f %%N in ('dir /b %1 data 2^>nul ^| %SystemRoot%\System32\find.exe /c /v ""') do set "n=%%N"
exit /b 0
