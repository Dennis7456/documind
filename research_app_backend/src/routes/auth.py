from flask import Blueprint, request, jsonify, current_app
from src.models.user import User, db
from itsdangerous import URLSafeTimedSerializer, SignatureExpired, BadTimeSignature
from flask_mail import Message, Mail

auth_bp = Blueprint("auth", __name__)
mail = Mail()

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({"message": "Missing username, email, or password"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"message": "Email already registered"}), 409

    user = User(username=username, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    # Send confirmation email
    serializer = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])
    token = serializer.dumps(email, salt="email-confirm")
    msg = Message("Confirm Your Email", sender="noreply@documind.com", recipients=[email])
    link = f"{request.url_root}api/auth/confirm/{token}"
    msg.body = f"Your link to confirm your email is {link}"
    mail.send(msg)

    return jsonify({"message": "User registered successfully. Please check your email to confirm your account.", "user_id": user.id}), 201

@auth_bp.route("/confirm/<token>")
def confirm_email(token):
    serializer = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])
    try:
        email = serializer.loads(token, salt="email-confirm", max_age=3600)  # Token valid for 1 hour
    except SignatureExpired:
        return jsonify({"message": "The confirmation link has expired."}), 400
    except BadTimeSignature:
        return jsonify({"message": "Invalid confirmation link."}), 400

    user = User.query.filter_by(email=email).first()
    if user:
        if user.confirmed:
            return jsonify({"message": "Account already confirmed."}), 200
        user.confirmed = True
        db.session.commit()
        return jsonify({"message": "Email confirmed successfully!"}), 200
    return jsonify({"message": "User not found."}), 404

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()

    if user and user.check_password(password):
        if not user.confirmed:
            return jsonify({"message": "Please confirm your email before logging in."}), 401
        # In a real application, you would generate a JWT token here
        return jsonify({"message": "Login successful", "user_id": user.id}), 200
    return jsonify({"message": "Invalid credentials"}), 401

@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    data = request.get_json()
    email = data.get("email")

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({"message": "If an account with that email exists, a password reset link has been sent."}), 200

    serializer = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])
    token = serializer.dumps(email, salt="password-reset")
    msg = Message("Password Reset Request", sender="noreply@documind.com", recipients=[email])
    link = f"{request.url_root}api/auth/reset-password/{token}"
    msg.body = f"Click here to reset your password: {link}"
    mail.send(msg)

    return jsonify({"message": "If an account with that email exists, a password reset link has been sent."}), 200

@auth_bp.route("/reset-password/<token>", methods=["POST"])
def reset_password(token):
    serializer = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])
    try:
        email = serializer.loads(token, salt="password-reset", max_age=3600)
    except SignatureExpired:
        return jsonify({"message": "The password reset link has expired."}), 400
    except BadTimeSignature:
        return jsonify({"message": "Invalid password reset link."}), 400

    data = request.get_json()
    new_password = data.get("new_password")

    if not new_password:
        return jsonify({"message": "New password is required."}), 400

    user = User.query.filter_by(email=email).first()
    if user:
        user.set_password(new_password)
        db.session.commit()
        return jsonify({"message": "Password has been reset successfully."}), 200
    return jsonify({"message": "User not found."}), 404


