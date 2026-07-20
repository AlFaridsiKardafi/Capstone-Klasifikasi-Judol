from flask import Blueprint, request, jsonify

from services.prediction import predict_comment

from config.database import db
from models.komentar import Komentar

predict = Blueprint("predict", __name__)


# ======================================
# PREDIKSI KOMENTAR
# ======================================
@predict.route("/predict", methods=["POST"])
def predict_text():

    data = request.get_json()

    komentar = data["komentar"]

    hasil = predict_comment(komentar)

    kategori = "Judi Online" if hasil == 1 else "Non Judi"

    # Simpan ke database
    data_baru = Komentar(

        isi_komentar=komentar,

        hasil_prediksi=hasil

    )

    db.session.add(data_baru)
    db.session.commit()

    return jsonify({

        "komentar": komentar,

        "hasil": hasil,

        "kategori": kategori

    })


# ======================================
# RIWAYAT PREDIKSI
# ======================================
@predict.route("/history", methods=["GET"])
def history():

    data = Komentar.query.order_by(
        Komentar.id_komentar.desc()
    ).all()

    hasil = []

    for item in data:

        hasil.append({

            "id": item.id_komentar,

            "komentar": item.isi_komentar,

            "hasil": item.hasil_prediksi,

            "kategori": "Judi Online" if item.hasil_prediksi == 1 else "Non Judi",

            "tanggal": item.tanggal_input.strftime("%d-%m-%Y %H:%M")
            if item.tanggal_input else "-"

        })

    return jsonify(hasil)