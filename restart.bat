@echo off
chcp 65001 >nul
echo 正在停止旧的 MkDocs 进程...
taskkill /f /im python.exe /fi "WINDOWTITLE eq mkdocs*" >nul 2>&1
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":8000"') do (
    taskkill /f /pid %%a >nul 2>&1
)
echo 启动 MkDocs 服务器...
cd /d "%~dp0"
start "mkdocs-server" cmd /k "mkdocs serve --dev-addr=0.0.0.0:8000"
timeout /t 3 >nul
start http://localhost:8000
echo 服务器已启动：http://localhost:8000
