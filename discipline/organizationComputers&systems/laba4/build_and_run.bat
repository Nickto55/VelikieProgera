@echo off
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0build_and_run.ps1" %*
pause
