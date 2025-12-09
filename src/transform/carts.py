import os
import pandas as pd
import json
from src.utils.config import RAW_DIR, CLEAN_DIR

RAW_FILE = os.path.join(RAW_DIR, "carts.json")
CLEAN_FILE = os.path.join(CLEAN_DIR, "carts.csv")

def transform_carts():
    """Transforme les données utilisateurs et retourne un DataFrame"""
    if not os.path.exists(RAW_FILE):
        raise FileNotFoundError(f"❌ Fichier introuvable : {RAW_FILE}")

    with open(RAW_FILE, "r") as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    # Normaliser la colonne "products"
    products_expanded = df.explode("products").reset_index(drop=True)

    # Extraire productId et quantity depuis le dict
    products_expanded["productId"] = products_expanded["products"].apply(lambda x: x["productId"])
    products_expanded["quantity"] = products_expanded["products"].apply(lambda x: x["quantity"])

    # Supprimer la colonne originale + __v
    products_expanded = products_expanded.drop(columns=["products", "__v"])

    return products_expanded


def transform_carts_task():
    """Version utilisable dans Airflow : transforme + écrit carts.csv"""
    df = transform_carts()

    # S’assurer que le dossier existe
    os.makedirs(CLEAN_DIR, exist_ok=True)

    # Sauvegarde
    df.to_csv(CLEAN_FILE, index=False)

    print(f"✅ carts.csv écrit dans {CLEAN_FILE}")
    print("\n--- Aperçu df ---")
    print(df.head())

    return True


if __name__ == "__main__":
    transform_carts_task()
