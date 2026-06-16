from config.database import db

class Komentar(db.Model):
    __tablename__ = 'komentar'

    id_komentar = db.Column(db.Integer, primary_key=True)
    id_user = db.Column(db.Integer)
    isi_komentar = db.Column(db.Text)
    tanggal_input = db.Column(db.DateTime)