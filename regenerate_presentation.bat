@echo off
setlocal
cd /d "%~dp0"
if errorlevel 1 exit /b 1
set "RENDER_DATE=10/12/2026"
set "RENDER_START_TIME=09:00"
python render_library.py --date "%RENDER_DATE%" --start-time "%RENDER_START_TIME%"
exit /b %errorlevel%
