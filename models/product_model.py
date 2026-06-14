from database import get_connection


def _to_non_negative_int(value, field_name):
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field_name} deve ser um número inteiro.")
    if number < 0:
        raise ValueError(f"{field_name} não pode ser negativo.")
    return number


def list_products(search=""):
    term = f"%{search.strip()}%"
    with get_connection() as conn:
        return conn.execute(
            """
            SELECT *,
                   CASE WHEN quantity <= min_quantity THEN 1 ELSE 0 END AS low_stock
            FROM products
            WHERE name LIKE ? OR COALESCE(sku, '') LIKE ? OR COALESCE(category, '') LIKE ?
            ORDER BY low_stock DESC, name ASC
            """,
            (term, term, term),
        ).fetchall()


def get_product(product_id):
    with get_connection() as conn:
        return conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()


def list_low_stock():
    with get_connection() as conn:
        return conn.execute(
            """
            SELECT * FROM products
            WHERE quantity <= min_quantity
            ORDER BY (min_quantity - quantity) DESC, name
            """
        ).fetchall()


def create_product(data):
    name = data.get("name", "").strip()
    if not name:
        raise ValueError("Nome do produto é obrigatório.")
    quantity = _to_non_negative_int(data.get("quantity"), "Quantidade inicial")
    min_quantity = _to_non_negative_int(data.get("min_quantity"), "Quantidade mínima")
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO products (name, sku, category, unit, quantity, min_quantity, location)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                data.get("sku", "").strip() or None,
                data.get("category", "").strip(),
                data.get("unit", "un").strip() or "un",
                quantity,
                min_quantity,
                data.get("location", "").strip(),
            ),
        )
        conn.commit()


def update_product(product_id, data):
    name = data.get("name", "").strip()
    if not name:
        raise ValueError("Nome do produto é obrigatório.")
    min_quantity = _to_non_negative_int(data.get("min_quantity"), "Quantidade mínima")
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE products
            SET name = ?, sku = ?, category = ?, unit = ?, min_quantity = ?, location = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (
                name,
                data.get("sku", "").strip() or None,
                data.get("category", "").strip(),
                data.get("unit", "un").strip() or "un",
                min_quantity,
                data.get("location", "").strip(),
                product_id,
            ),
        )
        conn.commit()
