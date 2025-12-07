@echo off
echo ========================================
echo   RAG Q&A Chatbot - Demarrage
echo ========================================
echo.

echo [1/3] Verification des installations...
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: pip n'est pas installe
    pause
    exit /b 1
)

npm --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: npm n'est pas installe
    pause
    exit /b 1
)

echo [2/3] Lancement du backend sur http://localhost:8000
start "Backend FastAPI" cmd /k "cd backend && py -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

timeout /t 3 >nul

echo [3/3] Lancement du frontend sur http://localhost:3000
start "Frontend Next.js" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo   Application lancee avec succes!
echo ========================================
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:3000
echo   API Docs: http://localhost:8000/docs
echo ========================================
echo.
pause
