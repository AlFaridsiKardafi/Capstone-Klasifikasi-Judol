from flask import Blueprint, jsonify
import json

evaluation = Blueprint("evaluation", __name__)


@evaluation.route("/evaluation", methods=["GET"])
def get_evaluation():

    with open("ml/evaluation.json", "r") as f:
        evaluation_data = json.load(f)

    with open("ml/confusion_matrix.json", "r") as f:
        confusion = json.load(f)

    return jsonify({

        "evaluation": evaluation_data,

        "confusion": confusion

    })