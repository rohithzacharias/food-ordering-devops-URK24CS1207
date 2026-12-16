import os
import secrets
from functools import wraps

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///food_ordering.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="customer")


class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    summary = db.Column(db.Text, nullable=False)
    total = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(30), default="Placed", nullable=False)


# Sample prices are whole rupees.
MENU = {
    "1": {"name": "Vegetable Biryani", "price": 90, "restaurant": "Green Kitchen"},
    "2": {"name": "Paneer Wrap", "price": 70, "restaurant": "Fresh Bites"},
    "3": {"name": "Veg Fried Rice", "price": 80, "restaurant": "Green Kitchen"},
}


@app.context_processor
def template_helpers():
    session.setdefault("csrf_token", secrets.token_hex(32))
    return {"csrf_token": session["csrf_token"]}


@app.before_request
def protect_forms():
    if request.method == "POST":
        token = session.get("csrf_token", "")
        if not token or not secrets.compare_digest(token, request.form.get("csrf_token", "")):
            abort(400)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in first.")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


def cart_details():
    items = [dict(MENU[key], id=key, quantity=quantity)
             for key, quantity in session.get("cart", {}).items() if key in MENU]
    return items, sum(item["price"] * item["quantity"] for item in items)


@app.get("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or len(name) > 100 or "@" not in email or len(email) > 120 or not 8 <= len(password) <= 128:
            flash("Enter a name, valid email, and a password of 8-128 characters.")
        elif User.query.filter_by(email=email).first():
            flash("That email is already registered.")
        else:
            db.session.add(User(name=name, email=email, password=generate_password_hash(password)))
            db.session.commit()
            flash("Registration successful. Please log in.")
            return redirect(url_for("login"))
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(email=request.form.get("email", "").strip().lower()).first()
        if user and check_password_hash(user.password, request.form.get("password", "")):
            session.clear()
            session["user_id"] = user.id
            session["name"] = user.name
            return redirect(url_for("menu"))
        flash("Invalid email or password.")
    return render_template("login.html")


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.get("/menu")
def menu():
    return render_template("menu.html", menu=MENU)


@app.post("/cart/add/<item_id>")
@login_required
def add_to_cart(item_id):
    if item_id not in MENU:
        abort(404)
    cart = session.get("cart", {})
    cart[item_id] = min(cart.get(item_id, 0) + 1, 20)
    session["cart"] = cart
    flash("Cart updated (maximum 20 of each item).")
    return redirect(url_for("menu"))


@app.route("/cart", methods=["GET", "POST"])
@login_required
def cart():
    items, total = cart_details()
    if request.method == "POST":
        if items:
            summary = ", ".join(f"{item['name']} x {item['quantity']}" for item in items)
            db.session.add(Order(user_id=session["user_id"], summary=summary, total=total))
            db.session.commit()
            session.pop("cart", None)
            flash("Your demo order has been placed!")
            return redirect(url_for("orders"))
        flash("Your cart is empty.")
    return render_template("cart.html", items=items, total=total)


@app.post("/cart/remove/<item_id>")
@login_required
def remove_from_cart(item_id):
    cart = session.get("cart", {})
    cart.pop(item_id, None)
    session["cart"] = cart
    return redirect(url_for("cart"))


@app.get("/orders")
@login_required
def orders():
    orders = Order.query.filter_by(user_id=session["user_id"]).order_by(Order.id.desc()).all()
    return render_template("orders.html", orders=orders)


@app.get("/restaurant")
def restaurant():
    return render_template("restaurant.html")


@app.get("/admin")
def admin():
    # Informational placeholder: no administrative data or actions.
    return render_template("admin.html")


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run()
