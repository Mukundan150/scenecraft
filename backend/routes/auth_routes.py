from flask import Blueprint, request, jsonify
from flask_jwt_extended import(
    create_access_token, create_refresh_token,set_access_cookies, set_refresh_cookies, jwt_required, get_jwt_identity, unset_jwt_cookies
)
from datetime import datetime
from ..securtity import hash_password, verify_password
from ..user_store import create_user, get_user, record_failed_login, reset_failed_attempts

bp = Blueprint("auth", __name__, url_prefix="/auth")

@bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    if not data.get("username") or not data.get("password"):
        return jsonify({"msg": "username & password required"}), 400
    if not create_user(data["username"], hash_password(data["password"])):
        return jsonify({"msg": "user exists"}), 400
    return jsonify({"msg": "user created"}), 201

@bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    user = get_user(data.get("username"))
    if not user:
        return jsonify({"msg": "bad credentials"}), 401
    
    if user["locked_until"] and user["locked_until"] > datetime.utcnow():
        return jsonify({"msg": "account locked"}), 403
    
    if not verify_password(data.get("password"), user["password_hash"]):
        record_failed_login(data["username"])
        return jsonify({"msg": "bad credentials"}), 401
    
    reset_failed_attempts(data["username"])
    access = create_access_token(identity=data["username"])
    refresh = create_refresh_token(identity=data["username"])
    resp = jsonify({"msg": "login ok"})
    set_access_cookies(resp, access)
    set_refresh_cookies(resp, refresh)
    return resp

@bp.route("/logout", methods=["POST"])
def logout():
    resp = jsonify({"msg": "logged out"})
    unset_jwt_cookies(resp)
    return resp