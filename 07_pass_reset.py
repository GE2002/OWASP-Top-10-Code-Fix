from datetime import datetime, timedelta, timezone
from hashlib import sha256
from secrets import token_urlsafe

from argon2 import PasswordHasher
from flask import request 
from sqlalchemy import update

password_hasher = PasswordHasher()

def token_hash(token):
    return sha256(token.encode("utf-8")).hexdigest()

@app.route("/request-password-reset", methods=["POST"])
def request_reset():
    email = request.form.get("email", "").strip()
    user = User.query.filter_by(email=email, email_verified=True).first()

    if user is not None:
        token = token_urlsafe(32)
        user.reset_token_hash = token_hash(token)
        user.reset_expires_at = datetime.now(timezone.utc) + timedelta(minutes=15)
        db.session.commit()
        queue_reset_email(user.email, token)

    return "If the account exists, a reset link will be sent", 202

@app.route("/reset_pwd", methods=["POST"])
def reset_pwd():
    token = request.form.get("token", "")
    new_pwd = request.form.get("new_pwd", "")
    if not token or not 15 <= len(new_pwd) <= 128:
        return "Enter a reset token and a password of 15 to 128 characters", 400

    change = (
        update(User)
        .where(
            User.reset_token_hash == token_hash(token),
            User.reset_expires_at > datetime.now(timezone.utc),
        )
        .values (
            password_hash=password_hasher.hash(new_pwd),
            reset_token_hash=None,
            reset_expires_at=None,
        )
    )
    result = db.session.execute(change)
    if result.rowcount != 1:
        db.session.rollback()
        return "Invalid or expired reset token", 400

    db.session.commit()
    return "Password reset"

