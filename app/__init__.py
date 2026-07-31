from flask import Flask, redirect, url_for # <-- Tambahkan redirect dan url_for
from config import Config
from flask_sqlalchemy import SQLAlchemy



db = SQLAlchemy()
app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# Rute Utama (Root) -> Langsung diarahkan ke Dashboard Pesanan
@app.route('/')
def index():
    return redirect(url_for('menu_bp.dashboard'))

# Blueprint
from app.routes.menu_routes import menu_bp
from app.routes.order_routes import order_bp
from app.routes.auth_routes import auth_bp

app.register_blueprint(menu_bp)
app.register_blueprint(order_bp)
app.register_blueprint(auth_bp)