@echo off
echo ===================================================
echo   SIMULADOR DE TRAFEGO EM TEMPO REAL - NOC AMI
echo ===================================================
echo Para parar o simulador, aperte CTRL + C.
echo.

:loop
echo [%time%] Gerando novos incidentes aleatorios na rede...
docker compose run --rm --entrypoint "python /app/gerar_massa.py" gerador-relatorio > NUL

echo [%time%] Processando e filtrando alertas...
docker compose run --rm gerador-relatorio > NUL

echo [%time%] Grafana atualizado! Aguardando 15 segundos...
timeout /t 15 /nobreak > NUL
echo.
goto loop