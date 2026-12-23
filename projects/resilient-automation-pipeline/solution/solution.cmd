@echo off
rem Resilient Automation Pipeline for CMD. Run it from the root that holds orders.txt (CRLF lines).
rem Argument: normal (default) or inject, which fails after staging.
rem Exit status: 0 published or unchanged, 2 rejected, 7 injected failure, 9 unexpected failure.
setlocal EnableExtensions DisableDelayedExpansion
set "tools=%SystemRoot%\System32"
set "mode=%~1"
if not defined mode set "mode=normal"
set "reason=mode"
if not "%mode%"=="normal" if not "%mode%"=="inject" goto reject

rem 1. Validate the input and calculate the total. Two records with CRLF are 10 bytes.
set "reason=input"
if not exist orders.txt goto reject
for %%F in (orders.txt) do if not "%%~zF"=="10" goto reject
call :count A
if not "%n%"=="1" goto reject
call :count B
if not "%n%"=="1" goto reject
set /a total=0
for /f "tokens=2 delims=|" %%Q in (orders.txt) do set /a total+=%%Q
set "reason=total"
if not "%total%"=="5" goto reject

rem 2. Look at what is already there before any write.
set "reason=stage-exists"
if exist stage.txt goto reject
if not exist result.txt goto stage
set "reason=result-conflict"
call :exact result.txt
if errorlevel 1 goto reject
if "%mode%"=="inject" goto stage
echo unchanged
exit /b 0

rem 3. Stage and verify the staged bytes.
:stage
>stage.txt echo total=%total%
if errorlevel 1 exit /b 9
call :exact stage.txt
if errorlevel 1 goto abandon
if not "%mode%"=="inject" goto publish
del /q stage.txt
if exist stage.txt exit /b 9
>&2 echo error=injected
exit /b 7

rem 4. Publish by rename and verify the final bytes. REN never replaces a file.
:publish
if exist result.txt goto abandon
ren stage.txt result.txt
if errorlevel 1 goto abandon
call :exact result.txt
if errorlevel 1 exit /b 9
echo published
exit /b 0

rem stage.txt belongs to this run, so remove it.
:abandon
del /q stage.txt
exit /b 9

:reject
>&2 echo error=%reason%
exit /b 2

rem Count the full lines with the ID in %1 and one digit.
:count
set "n="
for /f %%N in ('%tools%\findstr.exe /r /x /c:"%1|[0123456789]" orders.txt ^| %tools%\find.exe /c /v ""') do set "n=%%N"
exit /b 0

rem Status 0 only for the line total=5 and its CRLF: 9 bytes.
:exact
if not "%~z1"=="9" exit /b 1
set "content="
set /p content=<%1
rem !name! is read after CMD parses the line, so quotes or & in the value are only text.
setlocal EnableDelayedExpansion
if not "!content!"=="total=5" exit /b 1
exit /b 0
