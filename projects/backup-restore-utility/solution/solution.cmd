@echo off
rem Backup and Restore Utility for CMD. Run it from the root that holds source.
rem Exit status: 0 restored or already verified, 2 rejected, 9 unexpected failure.
setlocal EnableExtensions DisableDelayedExpansion

rem Check everything before the first write.
set "stage=source"
call :verified source
if errorlevel 1 goto reject
set "stage=backup"
if exist backup call :verified backup
if errorlevel 1 goto reject
set "stage=restored"
if exist restored call :verified restored
if errorlevel 1 goto reject
set "stage=backup-missing"
if exist restored if not exist backup goto reject

if exist restored goto already
if exist backup goto restore
call :copypair source backup
if errorlevel 1 exit /b 9

:restore
call :copypair backup restored
if errorlevel 1 exit /b 9
call :verified source
if errorlevel 1 exit /b 9
echo restored
exit /b 0

:already
echo already-verified
exit /b 0

:reject
>&2 echo error=%stage%
exit /b 2

rem Copy the two files from %1 to the new directory %2, then compare and verify.
:copypair
md %2
if errorlevel 1 exit /b 1
for %%F in (a.txt "demo report.txt") do (
    copy /b "%1\%%~F" "%2\%%~F" >nul || exit /b 1
    %SystemRoot%\System32\fc.exe /b "%1\%%~F" "%2\%%~F" >nul || exit /b 1
)
call :verified %2
if errorlevel 1 exit /b 1
exit /b 0

rem Status 0 only for a real directory with exactly the two files and their bytes.
:verified
set "real="
for /f "delims=" %%D in ('dir /b /a:d-l') do if "%%D"=="%1" set "real=1"
if not defined real exit /b 1
call :count /a %1
if not "%n%"=="2" exit /b 1
call :count /a:-d-l %1
if not "%n%"=="2" exit /b 1
call :content "%1\a.txt" 3 ABC
if errorlevel 1 exit /b 1
call :content "%1\demo report.txt" 5 READY
if errorlevel 1 exit /b 1
exit /b 0

rem The exact size plus the exact text leave no room for other bytes.
:content
if not exist "%~1" exit /b 1
if not "%~z1"=="%2" exit /b 1
set "content="
set /p content=<"%~1"
rem !name! is read after CMD parses the line, so quotes or & in the value are only text.
setlocal EnableDelayedExpansion
if not "!content!"=="%3" exit /b 1
exit /b 0

rem %1 is the DIR attribute filter, %2 the directory. The result goes to n.
:count
set "n="
for /f %%N in ('dir /b %1 "%2" 2^>nul ^| %SystemRoot%\System32\find.exe /c /v ""') do set "n=%%N"
exit /b 0
