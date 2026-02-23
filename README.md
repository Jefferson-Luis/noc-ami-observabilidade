# 🚀 Lab: Monitoramento de Disponibilidade com Docker & Python

Este projeto faz parte da minha transição estratégica para a área de **Cloud Infrastructure & SRE**. O objetivo é demonstrar o domínio técnico em conteinerização e automação de health checks.

## 🛠️ Tecnologias Utilizadas
- **Python 3.9**: Lógica de monitoramento sintético.
- **Docker**: Isolamento e portabilidade do agente de monitoramento.
- **GitHub**: Controle de versão e documentação.

## 📋 O que este script faz?
O agente realiza requisições HTTP para uma lista de serviços críticos e valida o status de retorno:
- Retorna `[OK]` para conexões bem-sucedidas (Status 200).
- Retorna `[ERRO]` ou `[ALERTA]` para falhas de conexão ou instabilidades.

## 🚀 Como executar o projeto
Se você tiver o Docker instalado, basta rodar:

```bash
# Build da imagem
docker build -t meu-monitor-saude .

# Execução do container
docker run meu-monitor-saude