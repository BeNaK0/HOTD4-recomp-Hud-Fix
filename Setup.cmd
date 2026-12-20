@echo off
setlocal
if not "%RECOMPLAUNCHER%"=="1" goto setup
if "%~1"=="" goto play
if /I "%~1"=="--no-launcher" goto play
if /I "%~1"=="--skip-launcher" goto play
if /I "%~1"=="--settings" goto play
:setup
set "SETUP_PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if defined PROCESSOR_ARCHITEW6432 set "SETUP_PS=%SystemRoot%\Sysnative\WindowsPowerShell\v1.0\powershell.exe"
"%SETUP_PS%" -NoProfile -ExecutionPolicy Bypass -STA -File "%~dp0setup.ps1" %*
set "SETUP_RESULT=%ERRORLEVEL%"
if not "%SETUP_RESULT%"=="0" echo Setup failed. Please read the error above.
if not "%RECOMPLAUNCHER%"=="1" if /I not "%~1"=="-RecompPrepare" pause
exit /b %SETUP_RESULT%

:play
"%~dp0Play HOTD4.cmd" %*
