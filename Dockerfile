# 1. Base leve para economizar banda e memória no servidor
FROM python:3.9-slim

# 2. Pasta de trabalho oficial da nossa automação
WORKDIR /app

# 3. Instalando o motor de dados (Pandas)
# Usamos o --no-cache-dir para a imagem ficar o menor possível
RUN pip install --no-cache-dir pandas

# 4. Trazendo o código e os dados para dentro da "maleta de ferramentas"
COPY gerar_relatorio.py .
COPY consumo.csv .

# 5. O comando de execução automática
CMD ["python", "gerar_relatorio.py"]