import os
import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "estoque.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"


def get_connection():
    """Retorna conexão SQLite configurada para usar linhas como dicionário."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(with_demo_data=True):
    """Cria o banco e insere usuários/produtos iniciais para apresentação."""
    os.makedirs(DATABASE_PATH.parent, exist_ok=True)
    with get_connection() as conn:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())

        total_users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if total_users == 0:
            conn.executemany(
                """
                INSERT INTO users (name, username, password_hash, role)
                VALUES (?, ?, ?, ?)
                """,
                [
                    ("Administrador do Sistema", "admin", generate_password_hash("admin123"), "Administrador"),
                    ("Operador de Estoque", "operador", generate_password_hash("operador123"), "Comum"),
                ],
            )

        if with_demo_data:
            total_products = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
            if total_products == 0:
                conn.executemany(
                    """
                    INSERT INTO products (name, sku, category, unit, quantity, min_quantity, location)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    [
                        ("Mouse USB", "INF-001", "Informática", "un", 12, 5, "Prateleira A1"),
                        ("Teclado ABNT2", "INF-002", "Informática", "un", 3, 5, "Prateleira A1"),
                        ("Cabo HDMI 2m", "CAB-001", "Cabos", "un", 8, 10, "Prateleira B2"),
                        ("Papel A4", "PAP-001", "Escritório", "pct", 25, 8, "Almoxarifado"),
                    ],
                )
        conn.commit()


if __name__ == "__main__":
    init_db()
    print(f"Banco criado em: {DATABASE_PATH}")
