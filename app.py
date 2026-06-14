from pathlib import Path
from sqlite3 import IntegrityError
from flask import Flask, flash, redirect, render_template, request, session, url_for
from database import DATABASE_PATH, init_db
from models.movement_model import create_movement, list_movements
from models.product_model import create_product, get_product, list_low_stock, list_products, update_product
from models.user_model import authenticate, create_user, list_users
from utils.auth import admin_required, login_required


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "troque-esta-chave-em-producao"

    if not Path(DATABASE_PATH).exists():
        init_db(with_demo_data=True)

    @app.context_processor
    def inject_user():
        return {"current_user": {"name": session.get("user_name"), "role": session.get("user_role")}}

    @app.route("/", methods=["GET"])
    def index():
        if session.get("user_id"):
            return redirect(url_for("dashboard"))
        return redirect(url_for("login"))

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "")
            password = request.form.get("password", "")
            user = authenticate(username, password)
            if user:
                session.clear()
                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                session["user_role"] = user["role"]
                flash("Login realizado com sucesso.", "success")
                return redirect(url_for("dashboard"))
            flash("Usuário ou senha inválidos.", "danger")
        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        flash("Sessão encerrada.", "info")
        return redirect(url_for("login"))

    @app.route("/dashboard")
    @login_required
    def dashboard():
        products = list_products()
        low_stock = list_low_stock()
        total_items = sum(int(p["quantity"]) for p in products)
        return render_template(
            "dashboard.html",
            product_count=len(products),
            total_items=total_items,
            low_stock=low_stock,
        )

    @app.route("/produtos")
    @login_required
    def products():
        search = request.args.get("q", "")
        return render_template("products.html", products=list_products(search), search=search)

    @app.route("/produtos/novo", methods=["GET", "POST"])
    @login_required
    def product_new():
        if request.method == "POST":
            try:
                create_product(request.form)
                flash("Produto cadastrado com sucesso.", "success")
                return redirect(url_for("products"))
            except IntegrityError:
                flash("Já existe produto com este SKU.", "danger")
            except ValueError as error:
                flash(str(error), "danger")
        return render_template("product_form.html", product=None)

    @app.route("/produtos/<int:product_id>/editar", methods=["GET", "POST"])
    @login_required
    def product_edit(product_id):
        product = get_product(product_id)
        if product is None:
            flash("Produto não encontrado.", "danger")
            return redirect(url_for("products"))
        if request.method == "POST":
            try:
                update_product(product_id, request.form)
                flash("Produto atualizado com sucesso.", "success")
                return redirect(url_for("products"))
            except IntegrityError:
                flash("Já existe produto com este SKU.", "danger")
            except ValueError as error:
                flash(str(error), "danger")
        return render_template("product_form.html", product=product)

    @app.route("/movimentacoes/nova", methods=["GET", "POST"])
    @login_required
    def movement_new():
        products_list = list_products()
        if request.method == "POST":
            try:
                create_movement(
                    int(request.form.get("product_id")),
                    int(session["user_id"]),
                    request.form.get("movement_type"),
                    request.form.get("quantity"),
                    request.form.get("reason", ""),
                )
                flash("Movimentação registrada e estoque atualizado.", "success")
                return redirect(url_for("movements"))
            except (TypeError, ValueError) as error:
                flash(str(error), "danger")
        return render_template("movement_form.html", products=products_list)

    @app.route("/movimentacoes")
    @login_required
    def movements():
        return render_template("movements.html", movements=list_movements())

    @app.route("/relatorios")
    @login_required
    def reports():
        return render_template("reports.html", products=list_products(), low_stock=list_low_stock())

    @app.route("/usuarios")
    @login_required
    @admin_required
    def users():
        return render_template("users.html", users=list_users())

    @app.route("/usuarios/novo", methods=["GET", "POST"])
    @login_required
    @admin_required
    def user_new():
        if request.method == "POST":
            try:
                create_user(
                    request.form.get("name", ""),
                    request.form.get("username", ""),
                    request.form.get("password", ""),
                    request.form.get("role", "Comum"),
                )
                flash("Usuário cadastrado com sucesso.", "success")
                return redirect(url_for("users"))
            except IntegrityError:
                flash("Já existe usuário com este login.", "danger")
            except ValueError as error:
                flash(str(error), "danger")
        return render_template("user_form.html")

    return app


app = create_app()

if __name__ == "__main__":
    init_db(with_demo_data=True)
    app.run(debug=True)
