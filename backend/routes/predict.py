from flask import Blueprint, request, jsonify

from services.prediction import predict_comment

predict = Blueprint('predict', __name__)

@predict.route('/predict', methods=['POST'])
def predict_text():

    data = request.get_json()

    komentar = data['komentar']

    hasil = predict_comment(komentar)

    kategori = "Judi Online" if hasil == 1 else "Non Judi"

    return jsonify({
        "komentar": komentar,
        "hasil": hasil,
        "kategori": kategori
    })