@echo off
echo Installing Backend Dependencies...
pip install -r backend/requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install backend dependencies.
    pause
    exit /b %errorlevel%
)

echo Installing Frontend Dependencies...
pip install -r frontend/requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install frontend dependencies.
    pause
    exit /b %errorlevel%
)

echo Starting Backend...
set KEYFILE=%CD%\keywords.json
start "Tagger Backend" python backend/app.py

echo Starting Frontend...
set BACKEND_URL=http://localhost:5000
start "Tagger Frontend" python frontend/app.py

echo App started!
echo Frontend: http://localhost:8000
echo Backend: http://localhost:5000
pause
