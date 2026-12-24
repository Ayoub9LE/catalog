CREATE TABLE IF NOT EXISTS products (
    id          integer PRIMARY KEY,
    name        text    NOT NULL,
    price_cents integer NOT NULL CHECK (price_cents > 0),
    stock       integer NOT NULL DEFAULT 0
);

INSERT INTO products (id, name, price_cents, stock) VALUES
    (1, 'Casque audio',       7900, 40),
    (2, 'Clavier mécanique',  9900, 25),
    (3, 'Souris sans fil',    3900, 80),
    (4, 'Écran 27 pouces',   24900, 12),
    (5, 'Webcam HD',          5900, 30),
    (6, 'Support ordinateur', 3400, 60)
ON CONFLICT (id) DO NOTHING;
