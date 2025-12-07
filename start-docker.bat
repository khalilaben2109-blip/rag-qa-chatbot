@echo off
echo ========================================
echo   RAG Q&A Chatbot - Docker
echo ========================================
echo.

docker --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Docker n'est pas installe
    pause
    exit /b 1
)

echo Lancement avec Docker Compose...
docker-compose up --build

pause
