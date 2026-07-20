from flask import Blueprint, jsonify, request
from config.database import db
from models.dataset import Dataset
from datetime import datetime
import pandas as pd
from routes.auth_helper import admin_only

dataset = Blueprint("dataset", __name__)

# ==========================
# GET DATASET
# ==========================
@dataset.route("/dataset", methods=["GET"])
def get_dataset():

    data = Dataset.query.order_by(
        Dataset.id_dataset.desc()
    ).all()

    hasil = []

    for item in data:

        hasil.append({

            "id": item.id_dataset,
            "komentar": item.komentar,
            "label": item.label,
            "kategori": "Judi Online" if item.label == 1 else "Non Judi",
            "tanggal": item.tanggal_input.strftime("%d-%m-%Y %H:%M")

        })

    return jsonify(hasil)


# ==========================
# TAMBAH DATASET
# ==========================
@dataset.route("/dataset", methods=["POST"])
def tambah_dataset():

    auth = admin_only()

    if auth:
        return auth

    data = request.get_json()

    dataset_baru = Dataset(

        komentar=data["komentar"],
        label=data["label"]

    )

    db.session.add(dataset_baru)
    db.session.commit()

    return jsonify({

        "message": "Dataset berhasil ditambahkan"

    })

# ==========================
# EDIT DATASET
# ==========================

@dataset.route("/dataset/<int:id>", methods=["PUT"])
def edit_dataset(id):

    auth = admin_only()

    if auth:
        return auth

    data = request.get_json()

    dataset = Dataset.query.get(id)

    if not dataset:
        return jsonify({
            "message": "Dataset tidak ditemukan"
        }), 404

    dataset.komentar = data["komentar"]
    dataset.label = int(data["label"])

    db.session.commit()

    return jsonify({
        "message": "Dataset berhasil diperbarui"
    }), 200
# ==========================
# DELETE DATASET
# ==========================
@dataset.route("/dataset/<int:id>", methods=["DELETE"])
def hapus_dataset(id):

    auth = admin_only()

    if auth:
        return auth

    dataset = Dataset.query.get(id)

    if not dataset:
        return jsonify({
            "message": "Dataset tidak ditemukan"
        }), 404

    db.session.delete(dataset)
    db.session.commit()

    return jsonify({
        "message": "Dataset berhasil dihapus"
    }), 200


# ==========================
# DELETE SEMUA DATASET
# ==========================
@dataset.route("/dataset", methods=["DELETE"])
def hapus_semua_dataset():

    auth = admin_only()

    if auth:
        return auth

    try:
        jumlah_dihapus = db.session.query(Dataset).delete(
            synchronize_session=False
        )
        db.session.commit()

        return jsonify({
            "message": f"{jumlah_dihapus} dataset berhasil dihapus",
            "jumlah_dihapus": jumlah_dihapus
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({
            "message": "Gagal menghapus seluruh dataset"
        }), 500


# ======================================
# UPLOAD DATASET CSV
# ======================================

@dataset.route("/dataset/upload", methods=["POST"])
def upload_dataset():

    auth = admin_only()

    if auth:
        return auth

    if "file" not in request.files:

        return jsonify({
            "message": "File tidak ditemukan"
        }), 400

    file = request.files["file"]

    if file.filename == "":

        return jsonify({
            "message": "Belum memilih file"
        }), 400

    try:

        df = pd.read_csv(file)

        if "komentar" not in df.columns or "label" not in df.columns:

            return jsonify({
                "message": "CSV harus memiliki kolom komentar dan label"
            }), 400

        jumlah = 0

        for _, row in df.iterrows():

            data = Dataset(

    komentar=row["komentar"],

    label=int(row["label"])

)

            db.session.add(data)

            jumlah += 1

        db.session.commit()

        return jsonify({

            "message": f"{jumlah} data berhasil diupload"

        }), 200

    except Exception as e:

        db.session.rollback()

        return jsonify({

            "message": str(e)

        }), 500
