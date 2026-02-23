import requests
import time

SERVICES = {
    "Google": "https://www.google.com",
    "GitHub": "https://github.com",
    "Erro_Simulado": "https://httpstat.us/503"
}

print("--- Iniciando Monitoramento Real ---")
for name, url in SERVICES.items():
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print(f"[OK] {name}: Online")
        else:
            print(f"[ALERTA] {name}: Status {response.status_code}")
    except Exception as e:
        print(f"[ERRO] {name}: {e}")
print("--- Monitoramento Finalizado ---")