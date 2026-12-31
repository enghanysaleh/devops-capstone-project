from flask import request, jsonify
from service import db
from service.models import Account


def register_routes(app):

    @app.route("/accounts", methods=["POST"])
    def create_account():
        data = request.get_json()
        account = Account(name=data["name"], email=data["email"])
        db.session.add(account)
        db.session.commit()
        return jsonify(account.serialize()), 201

    @app.route("/accounts", methods=["GET"])
    def list_accounts():
        accounts = Account.query.all()
        return jsonify([a.serialize() for a in accounts]), 200

    @app.route("/accounts/<int:account_id>", methods=["GET"])
    def read_account(account_id):
        account = Account.query.get_or_404(account_id)
        return jsonify(account.serialize()), 200

    @app.route("/accounts/<int:account_id>", methods=["PUT"])
    def update_account(account_id):
        account = Account.query.get_or_404(account_id)
        data = request.get_json()
        account.name = data.get("name", account.name)
        account.email = data.get("email", account.email)
        db.session.commit()
        return jsonify(account.serialize()), 200

    @app.route("/accounts/<int:account_id>", methods=["DELETE"])
    def delete_account(account_id):
        account = Account.query.get_or_404(account_id)
        db.session.delete(account)
        db.session.commit()
        return "", 204
