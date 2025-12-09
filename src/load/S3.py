import os
from src.utils.aws import get_s3_client
from src.utils.config import CLEAN_DIR, S3_BUCKET, S3_KEY_PRODUCTS, S3_KEY_USERS, S3_KEY_CARTS

def upload_to_s3():
    """Upload du fichier transformé vers S3"""
    local_file_products = os.path.join(CLEAN_DIR, "products.csv")
    local_file_users = os.path.join(CLEAN_DIR, "users.csv")
    local_file_carts = os.path.join(CLEAN_DIR, "carts.csv")

    if not os.path.exists(local_file_products):
        raise FileNotFoundError(f"❌ Fichier local introuvable : {local_file_products}")

    if not os.path.exists(local_file_users):
        raise FileNotFoundError(f"❌ Fichier local introuvable : {local_file_users}")

    if not os.path.exists(local_file_carts):
        raise FileNotFoundError(f"❌ Fichier local introuvable : {local_file_carts}")

    s3 = get_s3_client()
    s3.upload_file(local_file_products, S3_BUCKET, S3_KEY_PRODUCTS)
    s3.upload_file(local_file_users, S3_BUCKET, S3_KEY_USERS)
    s3.upload_file(local_file_carts, S3_BUCKET, S3_KEY_CARTS)

    print(f"✅ {local_file_products} uploadé vers s3://{S3_BUCKET}/{S3_KEY_PRODUCTS}")
    print(f"✅ {local_file_users} uploadé vers s3://{S3_BUCKET}/{S3_KEY_USERS}")
    print(f"✅ {local_file_carts} uploadé vers s3://{S3_BUCKET}/{S3_KEY_CARTS}")


if __name__ == "__main__":
    upload_to_s3()
