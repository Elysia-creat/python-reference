@echo off
chcp 65001 >nul
cd /d "%~dp0"

powershell -NoProfile -Command "if (Get-NetTCPConnection -LocalPort 5000 -State Listen -ErrorAction SilentlyContinue) { exit 0 } else { exit 1 }"
if %errorlevel%==0 (
    start "" "http://127.0.0.1:5000"
    exit /b
)

start "PyRef Server" ".venv\Scripts\python.exe" app.py
timeout /t 2 /nobreak >nul
start "" "http://127.0.0.1:5000"
