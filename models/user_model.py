from werkzeug.security import check_password_hash, generate_password_hash
from database import get_connection


def authenticate(username, password):
    with get_connection() as conn:
        user = conn.execute(
            "SELECT * FROM users WHERE username = ? AND active = 1", (username.strip(),)
        ).fetchone()
    if user and check_password_hash(user["password_hash"], password):
        return user
    return None


def list_users():
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, name, username, role, active, created_at FROM users ORDER BY name"
        ).fetchall()


def create_user(name, username, password, role):
    if role not in ("Administrador", "Comum"):
        raise ValueError("Perfil de usuário inválido.")
    if len(password) < 6:
        raise ValueError("A senha deve ter pelo menos 6 caracteres.")
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO users (name, username, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (name.strip(), username.strip(), generate_password_hash(password), role),
        )
        conn.commit()
