from flask import Blueprint, jsonify, request
from src.models.user import User, db
from flask_login import login_required, current_user

user_bp = Blueprint("user", __name__)

@user_bp.route("/profile", methods=["GET"])
@login_required
def get_user_profile():
    return jsonify(current_user.to_dict()), 200

@user_bp.route("/profile", methods=["PUT"])
@login_required
def update_user_profile():
    data = request.get_json()
    current_user.username = data.get("username", current_user.username)
    current_user.email = data.get("email", current_user.email)
    db.session.commit()
    return jsonify(current_user.to_dict()), 200

# Admin only - get all users (for demonstration, will need proper role management)
@user_bp.route("/users", methods=["GET"])
@login_required
def get_all_users():
    # In a real application, add role-based access control here
    users = User.query.all()
    return jsonify([user.to_dict() for user in users]), 200

# Admin only - delete user (for demonstration, will need proper role management)
@user_bp.route("/users/<int:user_id>", methods=["DELETE"])
@login_required
def delete_user(user_id):
    # In a real application, add role-based access control here
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted successfully"}), 200


