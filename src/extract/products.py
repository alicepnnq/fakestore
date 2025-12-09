import os
import requests
import json
from src.utils.config import RAW_DIR, FAKESTORE_API_PRODUCTS

RAW_FILE = os.path.join(RAW_DIR, "products.json")

def extract_products():
    """Récupère les products depuis l'API et renvoie la liste (Python)."""
    resp = requests.get(FAKESTORE_API_PRODUCTS, timeout=20)
    resp.raise_for_status()
    return resp.json()

def extract_products_task():
    """Version pour Airflow : extract + écrit users.json sur disque."""
    data = extract_products()
    os.makedirs(RAW_DIR, exist_ok=True)                 # s'assure que data/raw existe
    with open(RAW_FILE, "w") as f:
        json.dump(data, f, indent=2)
    print(f"✅ {len(data)} products extraits")
    print(f"📂 Fichier sauvegardé : {RAW_FILE}")
    return RAW_FILE

if __name__ == "__main__":
    extract_products_task()
