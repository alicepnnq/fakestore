import os
import pandas as pd
import json
from src.utils.config import RAW_DIR,CLEAN_DIR,DATA_DIR


# Fichiers d'entrée et de sortie
RAW_FILE = os.path.join(RAW_DIR,"products.json")
CLEAN_FILE = os.path.join(CLEAN_DIR, "products.csv")
STATS_FILE = os.path.join(DATA_DIR, "stats_by_category.csv")

def transform_products():
    # Charger les données brutes
    if not os.path.exists(RAW_FILE):
        raise FileNotFoundError(f"❌ Fichier introuvable : {RAW_FILE}")

    with open(RAW_FILE, "r") as f:
        data = json.load(f)

    # Convertir en DataFrame
    df = pd.DataFrame(data)

    # Nettoyage : garder les colonnes importantes
    df = df[["id", "title", "price", "category", "description"]]

    # Calculs : prix moyen par catégorie
    stats = df.groupby("category")["price"].mean().reset_index()
    stats.rename(columns={"price": "avg_price"}, inplace=True)

    return df, stats

def transform_products_task():
    """Version utilisable dans Airflow : transforme + écrit CSV"""
    df, stats = transform_products()  # bien décomposer le tuple

    # 🔑 S’assurer que le dossier existe
    os.makedirs(CLEAN_DIR, exist_ok=True)

    # Sauvegarde
    df.to_csv(CLEAN_FILE, index=False)
    stats.to_csv(STATS_FILE, index=False)

    print(f"✅ products.csv écrit dans {CLEAN_FILE}")
    print(f"✅ stats_by_category.csv écrit dans {STATS_FILE}")
    print("\n--- Aperçu df ---")
    print(df.head())
    print("\n--- Aperçu stats ---")
    print(stats.head())

    return True


if __name__ == "__main__":
    transform_products_task()
