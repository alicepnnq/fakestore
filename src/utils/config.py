import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = os.getenv("DATA_DIR", os.path.join(BASE_DIR, "data"))
RAW_DIR = os.path.join(DATA_DIR, "raw")
CLEAN_DIR = os.path.join(DATA_DIR, "clean")
STATS_FILE = os.path.join(DATA_DIR)

S3_BUCKET = "mon-bucket-fakestore"
S3_KEY_PRODUCTS = "products.csv"
S3_KEY_USERS = "users.csv"
S3_KEY_CARTS = "carts.csv"

FAKESTORE_API_PRODUCTS = "https://fakestoreapi.com/products"
FAKESTORE_API_USERS = "https://fakestoreapi.com/users"
FAKESTORE_API_CARTS = "https://fakestoreapi.com/carts"

SQL_DIR = os.getenv("SQL_DIR", os.path.join(BASE_DIR, "sql"))
