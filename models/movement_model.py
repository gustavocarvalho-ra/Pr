from database import get_connection


def _to_positive_int(value):
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError("Quantidade deve ser um número inteiro.")
    if number <= 0:
        raise ValueError("Quantidade deve ser maior que zero.")
    return number


def create_movement(product_id, user_id, movement_type, quantity_value, reason=""):
    quantity = _to_positive_int(quantity_value)
    if movement_type not in ("ENTRADA", "SAIDA"):
        raise ValueError("Tipo de movimentação inválido.")

    with get_connection() as conn:
        product = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        if product is None:
            raise ValueError("Produto não encontrado.")

        current_quantity = int(product["quantity"])
        if movement_type == "SAIDA" and quantity > current_quantity:
            raise ValueError("Saída não permitida: quantidade maior que o saldo em estoque.")

        new_quantity = current_quantity + quantity if movement_type == "ENTRADA" else current_quantity - quantity
        conn.execute(
            """
            INSERT INTO stock_movements (product_id, user_id, movement_type, quantity, reason)
            VALUES (?, ?, ?, ?, ?)
            """,
            (product_id, user_id, movement_type, quantity, reason.strip()),
        )
        conn.execute(
            "UPDATE products SET quantity = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (new_quantity, product_id),
        )
        conn.commit()


def list_movements():
    with get_connection() as conn:
        return conn.execute(
            """
            SELECT sm.*, p.name AS product_name, p.sku, u.name AS user_name
            FROM stock_movements sm
            JOIN products p ON p.id = sm.product_id
            JOIN users u ON u.id = sm.user_id
            ORDER BY sm.created_at DESC, sm.id DESC
            LIMIT 100
            """
        ).fetchall()
