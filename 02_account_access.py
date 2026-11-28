from flask import jsonify
from flask_login import current_user

@app.route("/account/<int:user_id>")
def get_acct(user_id):
    if not current_user.is_authenticated:
        return jsonify(error="Please sign in."), 401

    if user_id != current_user.id:
        return jsonify(error="Access denied."), 403

    user = db.query(User).filter_by(id=current_user.id).first()
    if user is None:
        return jsonify(error="Account not found."), 404

    return jsonify(id=user.id)