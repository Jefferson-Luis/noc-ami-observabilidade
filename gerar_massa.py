import csv
import random

print("Iniciando gerador de carga (1.000 hidrômetros)...")

with open('consumo.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    # Cabeçalho exigido pelo seu pipeline
    writer.writerow(['device_id', 'leitura_m3', 'status'])
    
    alertas_gerados = 0
    
    for i in range(1, 1001):
        # Cria o ID no formato H-0001, H-0002...
        device_id = f'H-{i:04d}'
        
        # Sorteio: 8% de chance de dar problema
        if random.random() < 0.08:
            status = 'ALERTA'
            # Simula hidrômetro travado (0) ou vazamento absurdo (50 a 80)
            leitura_m3 = round(random.choice([0.0, random.uniform(50.0, 80.0)]), 1)
            alertas_gerados += 1
        else:
            status = 'OK'
            # Consumo normal (entre 10 e 20 m3)
            leitura_m3 = round(random.uniform(10.0, 20.0), 1)
            
        writer.writerow([device_id, leitura_m3, status])

print(f"Sucesso! Arquivo 'consumo.csv' recriado com 1000 linhas.")
print(f"Total de incidentes simulados: {alertas_gerados}")