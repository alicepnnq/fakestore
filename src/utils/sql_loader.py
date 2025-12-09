import os
from utils.config import SQL_DIR

def load_queries(filename="queries.sql"):
    """
    Charge un fichier SQL contenant des requêtes au format :
    -- nom_requete:
    SELECT ...
    """
    queries = {}
    sql_path = os.path.join(SQL_DIR, filename)

    with open(sql_path, "r") as f:
        content = f.read()

    blocks = content.split("--")
    for block in blocks:
        if ":" in block:
            name, query = block.strip().split(":", 1)
            queries[name.strip()] = query.strip()
    return queries
