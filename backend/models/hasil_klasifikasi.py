from config.database import db

class HasilKlasifikasi(db.Model):
    __tablename__ = 'hasil_klasifikasi'

    id_hasil = db.Column(db.Integer, primary_key=True)
    id_komentar = db.Column(db.Integer)
    hasil = db.Column(db.String(50))
    confidence_score = db.Column(db.Float)
    model_digunakan = db.Column(db.String(50))