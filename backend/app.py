from flask import Flask, jsonify
from flask_cors import CORS
from flask_migrate import Migrate
from models import db
from routes import api

app = Flask(__name__)
CORS(app, origins=['*', 'http://localhost:3000', 'site.mcornes.com', 'mcornes.com']) # REMOVE SUBDOMAIN IF DEPLOYING ON MAIN DOMAIN

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dev.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate = Migrate(app, db)
app.register_blueprint(api)

@app.route("/api/hello")
def hello():
    return jsonify("hello!!")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
