import os
import requests
import json
from src.utils.config import RAW_DIR, FAKESTORE_API_CARTS

RAW_FILE = os.path.join(RAW_DIR, "carts.json")

def extract_carts():
    """Récupère les carts depuis l'API et renvoie la liste (Python)."""
    resp = requests.get(FAKESTORE_API_CARTS, timeout=20)
    resp.raise_for_status()
    return resp.json()

def extract_carts_task():
    """Version pour Airflow : extract + écrit users.json sur disque."""
    data = extract_carts()
    os.makedirs(RAW_DIR, exist_ok=True)                 # s'assure que data/raw existe
    with open(RAW_FILE, "w") as f:
        json.dump(data, f, indent=2)
    print(f"✅ {len(data)} carts extraits")
    print(f"📂 Fichier sauvegardé : {RAW_FILE}")
    return RAW_FILE

if __name__ == "__main__":
    extract_carts_task()
