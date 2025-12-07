@echo off
echo ========================================
echo   Redemarrage de l'application
echo ========================================
echo.

echo Fermeture des anciens processus...
taskkill /F /FI "WINDOWTITLE eq Backend*" >nul 2>&1
taskkill /F /FI "WINDOWTITLE eq Frontend*" >nul 2>&1
timeout /t 2 /nobreak >nul

echo.
echo Lancement du backend...
start "Backend FastAPI" cmd /k "cd /d %~dp0backend && py -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

timeout /t 3 /nobreak >nul

echo.
echo Lancement du frontend...
start "Frontend Next.js" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo ========================================
echo   Application relancee!
echo ========================================
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:3000
echo ========================================
echo.
echo Testez maintenant avec une question!
pause
