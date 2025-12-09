import os
from google.cloud import bigquery
import boto3
from io import BytesIO
import pandas as pd

def load_to_bigquery():
    """
    Charge les fichiers CSV depuis S3 vers BigQuery (tables raw).
    """
    # --- Variables d'environnement ---
    S3_BUCKET = os.getenv("S3_BUCKET", "mon-bucket-fakestore")
    GCP_PROJECT = os.getenv("GCP_PROJECT", "fakestore-data-pipeline")
    DATASET_ID = os.getenv("BQ_DATASET_RAW", "raw") #nom du dataset BigQuery dans lequel ton script va charger les tables.

    # --- Init clients ---
    s3 = boto3.client(
        "s3",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION", "eu-west-1")
    )
    bq_client = bigquery.Client(project=GCP_PROJECT)

    # --- Tables à charger ---
    tables = {
        "products": "products/products.csv",
        "users": "users/users.csv",
        "carts": "carts/carts.csv"
    }

    for table_name, s3_key in tables.items():
        print(f"🚀 Chargement de {s3_key} vers BigQuery ({DATASET_ID}.{table_name})")

        # 1️⃣ Lire le fichier CSV depuis S3
        obj = s3.get_object(Bucket=S3_BUCKET, Key=s3_key)
        df = pd.read_csv(BytesIO(obj["Body"].read()))

        # 2️⃣ Charger dans BigQuery
        table_id = f"{GCP_PROJECT}.{DATASET_ID}.{table_name}"
        job_config = bigquery.LoadJobConfig(
            write_disposition="WRITE_TRUNCATE",  # remplace à chaque run
            autodetect=True
        )

        load_job = bq_client.load_table_from_dataframe(df, table_id, job_config=job_config)
        load_job.result()  # Attendre la fin du job

        print(f"✅ Table {table_name} mise à jour ({len(df)} lignes)")

    print("🎯 Tous les fichiers S3 ont été chargés dans BigQuery (schéma RAW).")
