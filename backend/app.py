from flask import Flask
from flask_cors import CORS

from config.database import db

from routes.auth import auth
from routes.komentar import komentar
from routes.predict import predict
from routes.dataset import dataset
from routes.evaluation import evaluation
from routes.dashboard import dashboard

from models.user import User
from models.komentar import Komentar
from models.hasil_klasifikasi import HasilKlasifikasi


app = Flask(__name__)

CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = \
    "mysql+pymysql://root@localhost/capstone_judol"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# ==========================
# Register Blueprint
# ==========================

app.register_blueprint(auth, url_prefix="/api")
app.register_blueprint(komentar, url_prefix="/api")
app.register_blueprint(predict, url_prefix="/api")
app.register_blueprint(dataset, url_prefix="/api")
app.register_blueprint(evaluation, url_prefix="/api")
app.register_blueprint(dashboard, url_prefix="/api")


@app.route("/")
def home():

    return "Backend Capstone Judol Berjalan!"


if __name__ == "__main__":

    with app.app_context():

        db.create_all()

    print(app.url_map)

    app.run(debug=True)