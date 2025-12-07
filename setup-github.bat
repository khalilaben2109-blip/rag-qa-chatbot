@echo off
echo ========================================
echo   Configuration GitHub - RAG Q&A System
echo ========================================
echo.

echo Etape 1: Verification de Git...
git --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Git n'est pas installe
    echo Telecharger depuis: https://git-scm.com/
    pause
    exit /b 1
)
echo Git est installe.
echo.

echo Etape 2: Verification du statut Git...
git status >nul 2>&1
if errorlevel 1 (
    echo Initialisation du repository Git...
    git init
) else (
    echo Repository Git deja initialise.
)
echo.

echo Etape 3: Creation de la branch challenge...
git checkout -b challenge/khalil-aben-boutaieb 2>nul
if errorlevel 1 (
    echo Branch existe deja, basculement...
    git checkout challenge/khalil-aben-boutaieb
)
echo.

echo Etape 4: Ajout des fichiers...
git add .
echo.

echo Etape 5: Verification des fichiers a commiter...
git status
echo.

echo ========================================
echo   PROCHAINES ETAPES MANUELLES
echo ========================================
echo.
echo 1. Creer un repository PUBLIC sur GitHub:
echo    https://github.com/new
echo    Nom: rag-qa-chatbot
echo.
echo 2. Executer ces commandes:
echo.
echo    git commit -m "Initial commit: RAG Q&A System"
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/rag-qa-chatbot.git
echo.
echo    git push -u origin challenge/khalil-aben-boutaieb
echo.
echo 3. Remplacer YOUR_USERNAME par votre nom d'utilisateur GitHub
echo.
echo ========================================
echo.
pause
