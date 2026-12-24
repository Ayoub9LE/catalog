"""Connexion PostgreSQL. DATABASE_URL vient de l'environnement, jamais du code."""
import os

from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

pool = ConnectionPool(
    os.getenv("DATABASE_URL", ""),
    min_size=1,
    max_size=int(os.getenv("DB_POOL_SIZE", "5")),
    kwargs={"row_factory": dict_row},
    timeout=3,
    open=False,
)


def ping() -> None:
    with pool.connection() as conn:
        conn.execute("SELECT 1")
