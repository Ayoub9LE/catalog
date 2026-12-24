from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app import db, obs


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.pool.open(wait=False)
    yield
    db.pool.close()


app = FastAPI(title="catalog", lifespan=lifespan)
obs.setup(app, "catalog", db.ping)


@app.get("/products")
def list_products():
    with db.pool.connection() as conn:
        return conn.execute("SELECT id, name, price_cents, stock FROM products ORDER BY id").fetchall()


@app.get("/products/{product_id}")
def get_product(product_id: int):
    with db.pool.connection() as conn:
        row = conn.execute(
            "SELECT id, name, price_cents, stock FROM products WHERE id = %s", (product_id,)
        ).fetchone()
    if row is None:
        raise HTTPException(404, "Produit inconnu")
    return row
