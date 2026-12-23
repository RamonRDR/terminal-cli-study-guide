@echo off
rem Workspace Builder for CMD. Run it from the workspace root.
rem Exit status: 0 created or unchanged, 2 conflict, 9 unexpected failure.
setlocal EnableExtensions DisableDelayedExpansion
set "report=input\demo report.txt"

call :exact
if not errorlevel 1 goto unchanged
call :count /a .
if not "%n%"=="0" goto conflict

md input output logs
if errorlevel 1 exit /b 9
rem set /p writes no newline. Its status is not reliable: :exact checks the bytes.
<nul set /p "=READY" >"%report%"
call :exact
if errorlevel 1 exit /b 9
echo created
exit /b 0

:unchanged
echo unchanged
exit /b 0

:conflict
>&2 echo error=conflict
exit /b 2

rem Status 0 only for the exact tree: three real directories, one file, five bytes.
:exact
call :count /a .
if not "%n%"=="3" exit /b 1
call :count /a:d-l .
if not "%n%"=="3" exit /b 1
for %%D in (input output logs) do if not exist %%D exit /b 1
call :count /a input
if not "%n%"=="1" exit /b 1
call :count /a output
if not "%n%"=="0" exit /b 1
call :count /a logs
if not "%n%"=="0" exit /b 1
call :count /a:-d-l input
if not "%n%"=="1" exit /b 1
if not exist "%report%" exit /b 1
for %%F in ("%report%") do if not "%%~zF"=="5" exit /b 1
set "content="
set /p content=<"%report%"
rem !name! is read after CMD parses the line, so quotes or & in the value are only text.
setlocal EnableDelayedExpansion
if not "!content!"=="READY" exit /b 1
exit /b 0

rem %1 is the DIR attribute filter, %2 the directory. The result goes to n.
:count
set "n="
for /f %%N in ('dir /b %1 "%~2" 2^>nul ^| %SystemRoot%\System32\find.exe /c /v ""') do set "n=%%N"
exit /b 0
