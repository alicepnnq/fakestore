import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from src.utils.config import CLEAN_DIR

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
dotenv_path = os.path.join(BASE_DIR, ".env")
load_dotenv(dotenv_path)

DB_USER = os.getenv("POSTGRES_USER", "airflow")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "airflow")
DB_HOST = os.getenv("POSTGRES_HOST", "postgres")
DB_NAME = os.getenv("POSTGRES_DB", "fakestore")
DB_PORT = 5432

RAW_SCHEMA = "raw"

engine = create_engine(f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}", future=True)

def _table_exists(conn, schema, table):
    sql = text("""
        SELECT 1
        FROM information_schema.tables
        WHERE table_schema = :s AND table_name = :t
        LIMIT 1
    """)
    return conn.execute(sql, {"s": schema, "t": table}).scalar() is not None

def load_to_postgres():
    products = pd.read_csv(os.path.join(CLEAN_DIR, "products.csv"))
    users    = pd.read_csv(os.path.join(CLEAN_DIR, "users.csv"))
    carts    = pd.read_csv(os.path.join(CLEAN_DIR, "carts.csv"))

    with engine.begin() as conn:
        # Schéma
        conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS {RAW_SCHEMA};'))

        # TRUNCATE uniquement si la table existe
        for tbl in ("products", "users", "carts"):
            if _table_exists(conn, RAW_SCHEMA, tbl):
                conn.execute(text(f'TRUNCATE TABLE {RAW_SCHEMA}.{tbl} RESTART IDENTITY;'))

        # Charger (append) — créera la table si elle n'existe pas
        products.to_sql("products", con=conn, schema=RAW_SCHEMA, if_exists="append",
                        index=False, method="multi", chunksize=1000)
        users.to_sql("users", con=conn, schema=RAW_SCHEMA, if_exists="append",
                     index=False, method="multi", chunksize=1000)
        carts.to_sql("carts", con=conn, schema=RAW_SCHEMA, if_exists="append",
                     index=False, method="multi", chunksize=1000)

    print("✅ Données chargées dans raw (products, users, carts)")

if __name__ == "__main__":
    load_to_postgres()
