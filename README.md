# NOC AMI - Sistema de Monitoramento IoT em Tempo Real 📡📊

Este projeto é uma arquitetura ponta a ponta de Observabilidade e Engenharia de Dados, simulando o monitoramento de uma rede de Smart Metering (Medidores Inteligentes / IoT) para um Centro de Operações de Rede (NOC).

## 🚀 O Desafio
Monitorar 1.000 dispositivos IoT em tempo real, extrair inteligência de dados brutos e fornecer um Video Wall com tempo de reação imediato para a equipe de campo, destacando apenas os equipamentos com falha.

## 🛠️ Stack Tecnológica
* **Infraestrutura:** Docker & Docker Compose (Microserviços)
* **Engenharia de Dados (ETL):** Python (Pandas) + Script Gerador de Stress Test
* **Servidor Local:** Python HTTP Server
* **Visualização & KPIs:** Grafana
* **Automação:** Scripts `.bat` para inicialização (Start/Stop) e simulação de tráfego em tempo real.

## 🧠 Arquitetura da Solução
1. Um script Python injeta carga simulando 1.000 hidrômetros (Stress Test).
2. Um container com Pandas atua como motor de ETL, limpando os dados e isolando os incidentes.
3. Um servidor HTTP expõe os dados tratados via rede interna do Docker.
4. O Grafana consome o endpoint via CSV Data Source, exibindo KPIs dinâmicos (SLA e Contagem de Alertas) utilizando Thresholds de cores (Verde/Vermelho) para gestão visual de incidentes.