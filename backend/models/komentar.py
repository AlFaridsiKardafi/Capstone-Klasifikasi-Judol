from datetime import datetime

from config.database import db


class Komentar(db.Model):
    __tablename__ = "komentar"

    id_komentar = db.Column(
        db.Integer,
        primary_key=True
    )

    id_user = db.Column(
        db.Integer,
        nullable=True
    )

    isi_komentar = db.Column(
        db.Text,
        nullable=False
    )

    hasil_prediksi = db.Column(
        db.Integer,
        nullable=False
    )

    tanggal_input = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __init__(self, isi_komentar, hasil_prediksi, id_user=None):

        self.id_user = id_user
        self.isi_komentar = isi_komentar
        self.hasil_prediksi = hasil_prediksi