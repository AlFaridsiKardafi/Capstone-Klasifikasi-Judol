from flask import Flask
from config.database import db

from routes.auth import auth
from routes.komentar import komentar
from routes.predict import predict

from models.user import User
from models.komentar import Komentar
from models.hasil_klasifikasi import HasilKlasifikasi

print("APP INI DIJALANKAN")

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = \
'mysql+pymysql://root@localhost/capstone_judol'

db.init_app(app)

# Register Blueprint
app.register_blueprint(auth, url_prefix='/api')
app.register_blueprint(komentar, url_prefix='/api')
app.register_blueprint(predict, url_prefix='/api')

@app.route("/")
def home():
    return "Backend Capstone Judol Berjalan!"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    print(app.url_map)
    app.run(debug=True)