@echo off
REM Healthcare Ad Compliance Gate - Startup Script

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  🏥 Healthcare Ad Compliance Gate - Setup                     ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.9+
    exit /b 1
)
echo ✓ Python detected

REM Check Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found. Please install Node.js 16+
    exit /b 1
)
echo ✓ Node.js detected

echo.
echo Setting up backend...
cd backend
if not exist venv (
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)
echo ✓ Backend ready

echo.
echo Setting up frontend...
cd ..\frontend
if not exist node_modules (
    npm install
)
echo ✓ Frontend ready

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  Setup Complete!                                               ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.
echo Start the services:
echo   1. Backend: cd backend && python main.py
echo   2. Frontend: cd frontend && npm start
echo.
echo Or run: start_services.bat (in new terminals)
echo.
pause
