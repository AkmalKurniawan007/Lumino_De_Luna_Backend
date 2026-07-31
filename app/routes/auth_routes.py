# app/routes/auth_routes.py
from flask import Blueprint, request, jsonify
from app import db
from app.models.user import User
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/api/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        phone = data.get('phone')
        password = data.get('password')

        # Cek apakah email sudah terdaftar
        if User.query.filter_by(email=email).first():
            return jsonify({"error": "Email sudah digunakan!"}), 400

        # Enkripsi Password
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        # Simpan ke Database
        new_user = User(
            username=username,
            email=email,
            phone=phone,
            password_hash=hashed_password
        )
        db.session.add(new_user)
        db.session.commit()

        return jsonify({"message": "Registrasi berhasil!", "user": new_user.to_dict()}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@auth_bp.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        # Cari user berdasarkan email
        user = User.query.filter_by(email=email).first()

        # Cek ketersediaan user dan kecocokan password
        if user and check_password_hash(user.password_hash, password):
            return jsonify({
                "message": "Login berhasil!", 
                "user": user.to_dict()
            }), 200
        else:
            return jsonify({"error": "Email atau password salah!"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500