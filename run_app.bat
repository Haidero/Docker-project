@echo off
echo Checking for Docker...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker is NOT installed or not in your PATH.
    echo Please install Docker Desktop for Windows: https://www.docker.com/products/docker-desktop/
    echo After installing, restart this script.
    pause
    exit /b 1
)

echo Docker found. Checking if Docker daemon is running...
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker daemon is not running.
    echo Please start Docker Desktop and wait for it to initialize.
    pause
    exit /b 1
)

echo Starting application with Docker Compose...
docker-compose up --build
pause
