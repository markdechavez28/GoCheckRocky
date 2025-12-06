@echo off
REM Start all services
echo.
echo 🏥 Healthcare Ad Compliance Gate - Starting Services
echo.

REM Start backend in new window
echo Starting Backend on http://localhost:8000...
start "Backend - Compliance Engine" cmd /k "cd backend && call venv\Scripts\activate.bat && python main.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak

REM Start frontend in new window
echo Starting Frontend on http://localhost:3000...
set REACT_APP_API_URL=http://localhost:8000
start "Frontend - React UI" cmd /k "cd frontend && npm start"

echo.
echo ✓ Services started!
echo.
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Frontend: http://localhost:3000
echo.
pause
