from datetime import datetime
from config.database import db


class Dataset(db.Model):
    __tablename__ = "dataset"

    id_dataset = db.Column(
        db.Integer,
        primary_key=True
    )

    komentar = db.Column(
        db.Text,
        nullable=False
    )

    label = db.Column(
        db.Integer,
        nullable=False
    )

    tanggal_input = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __init__(self, komentar, label):

        self.komentar = komentar
        self.label = label