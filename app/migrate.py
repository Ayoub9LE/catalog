"""Applique schema.sql. À lancer avant de déployer une version qui en a besoin."""
import os
import pathlib

import psycopg

sql = (pathlib.Path(__file__).parent / "schema.sql").read_text()
with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    conn.execute(sql)
print("Schéma à jour")
