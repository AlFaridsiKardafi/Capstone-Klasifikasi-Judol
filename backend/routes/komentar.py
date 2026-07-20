from flask import Blueprint, jsonify
from models.komentar import Komentar

komentar = Blueprint("komentar", __name__)

@komentar.route("/history", methods=["GET"])
def history():

    data = Komentar.query.order_by(
        Komentar.id_komentar.desc()
    ).all()

    hasil=[]

    for item in data:

        hasil.append({

            "id":item.id_komentar,

            "komentar":item.isi_komentar,

            "hasil":item.hasil_prediksi,

            "kategori":"Judi Online" if item.hasil_prediksi==1 else "Non Judi",

            "tanggal":item.tanggal_input.strftime("%d-%m-%Y %H:%M")
            if item.tanggal_input
            else "-"

        })

    return jsonify(hasil)