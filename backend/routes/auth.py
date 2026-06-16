from flask import Blueprint, request, jsonify
from config.database import db
from models.user import User

auth = Blueprint('auth', __name__)

# REGISTER
@auth.route('/register', methods=['POST'])
def register():

    data = request.get_json()

    user = User(
        nama=data['nama'],
        username=data['username'],
        email=data['email'],
        password=data['password'],
        role='user'
    )

    db.session.add(user)
    db.session.commit()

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