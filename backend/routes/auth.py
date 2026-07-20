from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from config.database import db
from models.user import User

auth = Blueprint('auth', __name__)

# REGISTER
@auth.route('/register', methods=['POST'])
def register():

    data = request.get_json(silent=True) or {}

    required_fields = ("nama", "username", "email", "password")
    missing_fields = [field for field in required_fields if not str(data.get(field, "")).strip()]

    if missing_fields:
        return jsonify({
            "status": "error",
            "message": "Nama, username, email, dan password wajib diisi"
        }), 400

    nama = data["nama"].strip()
    username = data["username"].strip()
    email = data["email"].strip().lower()

    if User.query.filter(
        (User.username == username) | (User.email == email)
    ).first():
        return jsonify({
            "status": "error",
            "message": "Username atau email sudah terdaftar"
        }), 409

    user = User(
        nama=nama,
        username=username,
        email=email,
        password=data['password'],
        role='user'
    )

    try:
        db.session.add(user)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": "Username atau email sudah terdaftar"
        }), 409
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": "Database tidak dapat menyimpan akun. Coba lagi."
        }), 500

    return jsonify({
        "status": "success",
        "message": "Register berhasil"
    })


# LOGIN
@auth.route('/login', methods=['POST'])
def login():

    data = request.get_json()

    user = User.query.filter_by(
        username=data['username']
    ).first()

    if not user:
        return jsonify({
            "status": "error",
            "message": "Username tidak ditemukan"
        }), 404

    if user.password != data['password']:
        return jsonify({
            "status": "error",
            "message": "Password salah"
        }), 401

    return jsonify({
        "status": "success",
        "message": "Login berhasil",
        "user": {
            "id": user.id_user,
            "nama": user.nama,
            "username": user.username,
            "role": user.role
        }

    })
