@echo off
echo ========================================
echo   Ingestion des documents
echo ========================================
echo.

cd backend
py -m app.services.ingest

echo.
echo Ingestion terminee!
pause
