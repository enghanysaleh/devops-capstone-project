from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_talisman import Talisman

db = SQLAlchemy()
talisman = Talisman()


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///accounts.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    CORS(app)
    talisman.init_app(app, force_https=False)

    from service.routes import register_routes
    register_routes(app)

    with app.app_context():
        db.create_all()

    return app
