import sqlite3

conn = sqlite3.connect("SalesDB/sales.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    total_amount REAL NOT NULL
)
""")


cursor.execute("""
INSERT INTO customers (customer_name, product_name, quantity, price, total_amount)
VALUES
('John Doe', 'Laptop', 1, 1000, 1000),
('Jane Smith', 'Mouse', 2, 25, 50),
('Bob Johnson', 'Keyboard', 1, 75, 75)
""")

conn.commit()
conn.close()


"""
Un database embedded è un database che:
- gira dentro il processo dell’applicazione
- non ha un server separato
- legge/scrive direttamente su un file locale
- non usa rete.

Quando usare SQLite:

✔ prototipi
✔ app desktop
✔ piccoli tool interni
✔ agent che interrogano dati locali
✔ sviluppo locale
"""