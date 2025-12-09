import os
import pandas as pd
import json
from src.utils.config import RAW_DIR, CLEAN_DIR

RAW_FILE = os.path.join(RAW_DIR, "users.json")
CLEAN_FILE = os.path.join(CLEAN_DIR, "users.csv")

def transform_users():
    """Transforme les données utilisateurs et retourne un DataFrame"""
    if not os.path.exists(RAW_FILE):
        raise FileNotFoundError(f"❌ Fichier introuvable : {RAW_FILE}")

    with open(RAW_FILE, "r") as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    # Décomposer les colonnes imbriquées
    df_address = pd.json_normalize(df["address"])
    df_name = pd.json_normalize(df["name"])

    # Fusionner
    df = pd.concat([df.drop(columns=["address", "name"]), df_address, df_name], axis=1)

    # Nom complet
    df["name"] = df["firstname"] + " " + df["lastname"]
    df["name"] = df["name"].str.title()

    # Mettre les premières lettres des villes en Majuscule
    df["city"] = df["city"].str.title()

    # Réorganiser les colonnes
    cols = ["id", "firstname", "lastname", "name", "email", "username", "phone",
            "city", "street", "zipcode"]
    df = df[[c for c in cols if c in df.columns]]

    return df


def transform_users_task():
    """Version utilisable dans Airflow : transforme + écrit users.csv"""
    df = transform_users()

    # S’assurer que le dossier existe
    os.makedirs(CLEAN_DIR, exist_ok=True)

    # Sauvegarde
    df.to_csv(CLEAN_FILE, index=False)

    print(f"✅ users.csv écrit dans {CLEAN_FILE}")
    print("\n--- Aperçu df ---")
    print(df.head())

    return True


if __name__ == "__main__":
    transform_users_task()
