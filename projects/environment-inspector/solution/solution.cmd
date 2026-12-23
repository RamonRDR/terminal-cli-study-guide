@echo off
rem Environment Inspector for CMD. It reads two names and never lists the environment.
rem Exit status: 0 accepted report, 2 required mode missing or invalid.
setlocal EnableExtensions DisableDelayedExpansion

rem !name! is read after CMD parses the line, so quotes or & in the value are only text.
setlocal EnableDelayedExpansion
if not "!M07_MODE!"=="demo" goto reject
rem CMD has no empty value: a name is defined or absent.
set "region=ABSENT"
if defined M07_REGION set "region=PRESENT"

echo M07_MODE=%M07_MODE%
echo M07_REGION=%region%
exit /b 0

rem The rejected value is not shown: it could be private.
:reject
>&2 echo error=mode-missing-or-invalid
exit /b 2
