@echo off
echo ========================================
echo   Tests du projet RAG Q^&A Chatbot
echo ========================================
echo.

echo [1/4] Test du vector store...
if exist backend\vectorstore\index.faiss (
    echo    ✓ Vector store existe
) else (
    echo    ✗ Vector store manquant - Lancez ingest.bat
    pause
    exit /b 1
)

echo.
echo [2/4] Test du backend Python...
cd backend
py -c "from app.services.rag import answer_question; answer, sources = answer_question('test'); print('   ✓ Backend fonctionne'); print('   Sources:', sources)" 2>nul
if errorlevel 1 (
    echo    ✗ Erreur backend
    cd ..
    pause
    exit /b 1
)
cd ..

echo.
echo [3/4] Test de l'API FastAPI...
py -c "import sys; sys.path.insert(0, 'backend'); from app.routers.ask import ask_question, AskRequest; req = AskRequest(question='test'); result = ask_question(req); print('   ✓ API fonctionne'); print('   Keys:', list(result.keys()))" 2>nul
if errorlevel 1 (
    echo    ✗ Erreur API
    pause
    exit /b 1
)

echo.
echo [4/4] Test du build frontend...
cd frontend
call npm run build >nul 2>&1
if errorlevel 1 (
    echo    ✗ Erreur build frontend
    cd ..
    pause
    exit /b 1
)
echo    ✓ Frontend build OK
cd ..

echo.
echo ========================================
echo   ✓ Tous les tests sont passes!
echo ========================================
echo.
pause
