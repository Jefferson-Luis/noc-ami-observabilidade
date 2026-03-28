
import pandas as pd

# Simulando a leitura dos dados do NOC
df = pd.read_csv('consumo.csv')

# Filtrando apenas o que precisa de atenção (suporte de campo)
alertas = df[df['status'] == 'ALERTA']

print("--- RELATÓRIO DE INCIDENTES (NOC AMI) ---")
print(alertas)
alertas.to_csv('relatorio_final.csv', index=False)
print("\nRelatório gerado com sucesso para o time de campo!")