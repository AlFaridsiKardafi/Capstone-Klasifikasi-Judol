from flask import Blueprint, jsonify
from models.dataset import Dataset
from models.komentar import Komentar
from models.hasil_klasifikasi import HasilKlasifikasi

dashboard = Blueprint("dashboard", __name__)


@dashboard.route("/dashboard", methods=["GET"])
def get_dashboard():

    total_dataset = Dataset.query.count()

    total_prediksi = Komentar.query.count()

    total_judi = Komentar.query.filter_by(
        hasil_prediksi=1
    ).count()

    total_non_judi = Komentar.query.filter_by(
        hasil_prediksi=0
    ).count()

    return jsonify({

        "dataset": total_dataset,

        "prediksi": total_prediksi,

        "judi": total_judi,

        "non_judi": total_non_judi,

        "accuracy": 96.18

    })