# MAIN APP

from flask import Flask, request, jsonify
import jwt
import datetime

from config import *
from auth.jwt_auth import token_required, admin_required

from controllers.user_controller import *
from controllers.department_controller import *

app = Flask(__name__)

# =========================
# DEMO HOME PAGE (Browser-friendly)
# =========================
@app.route("/", methods=["GET"])
def home():
    return """
    <h2>User API is deployed successfully!</h2>
    <p>Use POST /login with JSON: {"username":"admin","password":"admin"}</p>
    <p>Check /users and /departments endpoints with JWT token.</p>
    <p>Adminer (DB UI) available at <a href='/adminer'>http://YOUR_EC2_IP:8080</a></p>
    """

# -------------------------
# LOGIN API
# -------------------------
@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    # ADMIN LOGIN
    if data["username"] == "admin" and data["password"] == "admin":
        role = "admin"

    # USER LOGIN
    elif data["username"] == "user" and data["password"] == "user":
        role = "user"

    else:
        return jsonify({"error":"Invalid credentials"}),401

    payload = {
        "username": data["username"],
        "role": role,
        "exp": datetime.datetime.utcnow() +
               datetime.timedelta(seconds=JWT_EXP_SECONDS)
    }

    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGO)

    return jsonify({"token":token})

# =========================
# USER APIs
# =========================

# CREATE USER
@app.route("/users",methods=["POST"])
@token_required
@admin_required
def create_user():
    return create_user_controller()

# GET ALL USERS
@app.route("/users",methods=["GET"])
@token_required
def get_users():
    return get_users_controller()

# GET USER BY ID
@app.route("/users/<int:id>",methods=["GET"])
@token_required
def get_user(id):
    return get_user_by_id_controller(id)

# UPDATE USER
@app.route("/users/<int:id>",methods=["PUT"])
@token_required
@admin_required
def update_user(id):
    return update_user_controller(id)

# DELETE USER
@app.route("/users/<int:id>",methods=["DELETE"])
@token_required
@admin_required
def delete_user(id):
    return delete_user_controller(id)

# =========================
# DEPARTMENT APIs
# =========================

# CREATE
@app.route("/departments",methods=["POST"])
@token_required
@admin_required
def create_dept():
    return create_department()

# GET ALL
@app.route("/departments",methods=["GET"])
@token_required
def get_dept():
    return get_departments()

# GET BY ID
@app.route("/departments/<int:id>",methods=["GET"])
@token_required
def get_dept_by_id(id):
    return get_department(id)

# UPDATE
@app.route("/departments/<int:id>",methods=["PUT"])
@token_required
@admin_required
def update_dept(id):
    return update_department(id)

# DELETE
@app.route("/departments/<int:id>",methods=["DELETE"])
@token_required
@admin_required
def delete_dept(id):
    return delete_department(id)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)