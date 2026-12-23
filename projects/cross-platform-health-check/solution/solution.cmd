@echo off
rem Cross-Platform Health Check for CMD. Run it from the root that holds health.txt.
rem It only reads. Exit status: 0 accepted report, 2 a required check failed.
setlocal EnableExtensions DisableDelayedExpansion

set "check=os"
if not "%OS%"=="Windows_NT" goto reject

rem VER prints: Microsoft Windows [Version 10.0.26100.1]. Keep only the number.
set "check=shell"
set "version="
for /f "tokens=2 delims=[]" %%V in ('ver') do for /f "tokens=2" %%N in ("%%V") do set "version=%%N"
if not defined version goto reject

rem Every match in PATH must be the known system file. No path is shown.
set "check=tool"
set "found="
for /f "delims=" %%T in ('%SystemRoot%\System32\where.exe $PATH:cmd.exe 2^>nul') do (
    set "found=1"
    if /i not "%%T"=="%SystemRoot%\System32\cmd.exe" goto reject
)
if not defined found goto reject

set "check=read"
if not exist health.txt goto reject
for %%F in (health.txt) do if not "%%~zF"=="5" goto reject
set "content="
set /p content=<health.txt
rem !name! is read after CMD parses the line, so quotes or & in the value are only text.
setlocal EnableDelayedExpansion
if not "!content!"=="READY" goto reject

echo os=windows
echo shell=cmd %version%
echo tool=OK
echo read=OK
exit /b 0

:reject
>&2 echo error=%check%
exit /b 2
