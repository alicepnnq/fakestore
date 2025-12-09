import os
import boto3
import certifi
from dotenv import load_dotenv
from src.utils.config import BASE_DIR

# Charger le .env à la racine du projet
dotenv_path = os.path.join(BASE_DIR, ".env")
load_dotenv(dotenv_path)


AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_DEFAULT_REGION = os.getenv("AWS_DEFAULT_REGION")

if not all([AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_DEFAULT_REGION]):
    raise ValueError("❌ Les clés AWS ne sont pas configurées !")

def get_s3_client():
    """Retourne un client boto3 S3 configuré avec certifi"""
    session = boto3.session.Session()
    return session.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_DEFAULT_REGION,
        verify=certifi.where()
    )
