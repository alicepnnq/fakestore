import os
import requests
import json
from src.utils.config import RAW_DIR, FAKESTORE_API_USERS

RAW_FILE = os.path.join(RAW_DIR, "users.json")

def extract_users():
    """Récupère les users depuis l'API et renvoie la liste (Python)."""
    resp = requests.get(FAKESTORE_API_USERS, timeout=20)
    resp.raise_for_status()
    return resp.json()

def extract_users_task():
    """Version pour Airflow : extract + écrit users.json sur disque."""
    data = extract_users()
    os.makedirs(RAW_DIR, exist_ok=True)                 # s'assure que data/raw existe
    with open(RAW_FILE, "w") as f:
        json.dump(data, f, indent=2)
    print(f"✅ {len(data)} users extraits")
    print(f"📂 Fichier sauvegardé : {RAW_FILE}")
    return RAW_FILE                                     # pratique pour debug

if __name__ == "__main__":
    extract_users_task()
