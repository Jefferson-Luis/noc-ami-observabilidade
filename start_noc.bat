@echo off
echo ===================================================
echo   INICIANDO CENTRAL DE MONITORAMENTO - NOC AMI
echo ===================================================
echo.

echo [1/3] Subindo a infraestrutura no Docker...
docker compose up -d

echo.
echo [2/3] Aguardando os servicos estabilizarem (10 segundos)...
timeout /t 10 /nobreak > NUL

echo.
echo [3/3] Abrindo o Dashboard no navegador...
start http://localhost:3000

echo.
echo ===================================================
echo   NOC OPERACIONAL! Bom plantao, Jefferson.
echo ===================================================
pause