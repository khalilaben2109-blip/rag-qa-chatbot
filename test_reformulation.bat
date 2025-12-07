@echo off
echo ========================================
echo TEST DES REPONSES REFORMULEES
echo ========================================
echo.

echo Test 1: Question "Who"
echo Question: Who is Jim Hawkins?
echo.
powershell -Command "$body = @{question='Who is Jim Hawkins?'} | ConvertTo-Json; $response = Invoke-RestMethod -Uri 'http://localhost:8000/ask' -Method Post -Body $body -ContentType 'application/json'; Write-Host 'Reponse:' $response.answer; Write-Host ''"
echo.

echo ========================================
echo Test 2: Question "What"
echo Question: What is the treasure?
echo.
powershell -Command "$body = @{question='What is the treasure?'} | ConvertTo-Json; $response = Invoke-RestMethod -Uri 'http://localhost:8000/ask' -Method Post -Body $body -ContentType 'application/json'; Write-Host 'Reponse:' $response.answer; Write-Host ''"
echo.

echo ========================================
echo Test 3: Question "Where"
echo Question: Where does the story take place?
echo.
powershell -Command "$body = @{question='Where does the story take place?'} | ConvertTo-Json; $response = Invoke-RestMethod -Uri 'http://localhost:8000/ask' -Method Post -Body $body -ContentType 'application/json'; Write-Host 'Reponse:' $response.answer; Write-Host ''"
echo.

echo ========================================
echo Test 4: Question "Why"
echo Question: Why did they go on this adventure?
echo.
powershell -Command "$body = @{question='Why did they go on this adventure?'} | ConvertTo-Json; $response = Invoke-RestMethod -Uri 'http://localhost:8000/ask' -Method Post -Body $body -ContentType 'application/json'; Write-Host 'Reponse:' $response.answer; Write-Host ''"
echo.

echo ========================================
echo TESTS TERMINES
echo ========================================
pause
