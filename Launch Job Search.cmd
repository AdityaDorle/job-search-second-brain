@echo off
setlocal
cd /d "%~dp0"
set "bundled=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\pythonw.exe"
if exist "%bundled%" (
    start "" "%bundled%" "%~dp0app.py" --discover
    exit /b
)
where pyw.exe >nul 2>&1
if not errorlevel 1 (
    start "" pyw.exe -3 "%~dp0app.py" --discover
    exit /b
)
where pythonw.exe >nul 2>&1
if not errorlevel 1 (
    start "" pythonw.exe "%~dp0app.py" --discover
    exit /b
)
echo Install Python 3.9 or newer with Tcl/Tk, then reopen this launcher.
pause

