@echo off
setlocal
cd /d "%~dp0"
if errorlevel 1 exit /b 1
python render_library.py
exit /b %errorlevel%
