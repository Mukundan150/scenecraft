from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token, JWTManager

# Placeholder for a database connection
# In a real app, you would connect to something like PostgreSQL or MongoDB
users = {}

def create_auth_app():
    app = Flask(__name__)
    CORS(app)
    Bcrypt(app)
    app.config["JWT_SECRET_KEY"] = "super-secret-key-change-me"  # Change this!
    JWTManager(app)

    @app.route("/auth/signup", methods=["POST"])
    def signup():
        email = request.json.get("email", None)
        password = request.json.get("password", None)
        
        if not email or not password:
            return jsonify({"msg": "Missing email or password"}), 400
        
        if email in users:
            return jsonify({"msg": "Email already exists"}), 409

        # In a real app, you'd hash the password
        # hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        users[email] = {"password": password} # Storing plaintext for simplicity, DO NOT DO THIS IN PROD
        
        return jsonify({"msg": "User created successfully"}), 201

    @app.route("/auth/login", methods=["POST"])
    def login():
        email = request.json.get("email", None)
        password = request.json.get("password", None)

        user = users.get(email, None)

        # In a real app, you'd check the hashed password
        # if not user or not bcrypt.check_password_hash(user['password'], password):
        if not user or user['password'] != password:
            return jsonify({"msg": "Bad email or password"}), 401

        access_token = create_access_token(identity=email)
        return jsonify(access_token=access_token)

    return app

if __name__ == "__main__":
    auth_app = create_auth_app()
    # Running on a different port to avoid conflict with the main app
    auth_app.run(port=5001, debug=True)
