@echo off
rem Log Analyzer for CMD. Run it from the root that holds events.log (CRLF lines).
rem Exit status: 0 accepted summary, 2 rejected log.
setlocal EnableExtensions DisableDelayedExpansion
set "tools=%SystemRoot%\System32"
rem FINDSTR ranges such as [a-z] can also match uppercase letters, so list them.
set "word=[abcdefghijklmnopqrstuvwxyz_][abcdefghijklmnopqrstuvwxyz_]*"

if not exist events.log goto input

rem /v lists the lines that match no full-line pattern: status 0 means at least one.
%tools%\findstr.exe /v /r /x /c:"INFO|%word%" /c:"WARN|%word%" /c:"ERROR|%word%" events.log >nul
if errorlevel 2 goto input
if not errorlevel 1 goto syntax

rem FOR /F skips blank lines, so compare its records with the physical lines.
rem FINDSTR /N puts a number and a colon before every line, blank ones included.
set "lines="
set /a records=0
for /f %%N in ('%tools%\findstr.exe /n "^" events.log ^| %tools%\find.exe /c ":"') do set "lines=%%N"
for /f "delims=" %%R in (events.log) do set /a records+=1
if not defined lines goto input
if "%records%"=="0" goto syntax
if not "%lines%"=="%records%" goto syntax

for %%L in (INFO WARN ERROR) do call :level %%L
if not "%INFO%,%WARN%,%ERROR%"=="2,1,1" goto semantic
echo INFO=%INFO%
echo WARN=%WARN%
echo ERROR=%ERROR%
exit /b 0

:input
>&2 echo error=input
exit /b 2

:syntax
>&2 echo error=syntax
exit /b 2

:semantic
>&2 echo error=semantic
exit /b 2

rem Count the lines that begin with the level in %1 and a separator.
:level
set "%1="
for /f %%N in ('%tools%\findstr.exe /b /l /c:"%1|" events.log ^| %tools%\find.exe /c /v ""') do set "%1=%%N"
exit /b 0
