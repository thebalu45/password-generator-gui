@echo off
setlocal
cd /d "%~dp0"
python "%~dp0password-generator-server.py"
if errorlevel 1 (
  echo.
  echo Could not start the project. Make sure Python is installed and available as "python".
  pause
)