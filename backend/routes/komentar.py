from flask import Blueprint, request, jsonify
from config.database import db
from models.komentar import Komentar
from datetime import datetime

komentar = Blueprint('komentar', __name__)

# POST KOMENTAR
@komentar.route('/komentar', methods=['POST'])
def tambah_komentar():

    data = request.get_json()

    komentar_baru = Komentar(
        id_user=data['id_user'],
        isi_komentar=data['isi_komentar'],
        tanggal_input=datetime.now()
    )

    db.session.add(komentar_baru)
    db.session.commit()

    return jsonify({
        "status": "success",
        "message": "Komentar berhasil ditambahkan"
    })


# GET KOMENTAR
@komentar.route('/komentar', methods=['GET'])
def get_komentar():

    komentar_list = Komentar.query.all()

    hasil = []

    for k in komentar_list:
        hasil.append({
            "id_komentar": k.id_komentar,
            "id_user": k.id_user,
            "isi_komentar": k.isi_komentar,
            "tanggal_input": str(k.tanggal_input)
        })

    return jsonify(hasil)