# JWT AUTHENTICATION + AUTHORIZATION

import jwt
from functools import wraps
from flask import request, jsonify
from config import JWT_SECRET, JWT_ALGO


# -----------------------------
# AUTHENTICATION
# -----------------------------
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):

        # GET HEADER
        auth = request.headers.get("Authorization")

        if not auth:
            return jsonify({"error": "Authorization missing"}), 401

        try:
            # SPLIT BEARER TOKEN
            bearer, token = auth.split()

            if bearer.lower() != "bearer":
                return jsonify({"error": "Invalid token"}), 401

            # DECODE JWT
            decoded = jwt.decode(
                token,
                JWT_SECRET,
                algorithms=[JWT_ALGO]
            )

            request.user = decoded

        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expired"}), 401

        except:
            return jsonify({"error": "Invalid token"}), 401

        return f(*args, **kwargs)

    return decorated


# -----------------------------
# AUTHORIZATION (ADMIN ONLY)
# -----------------------------
def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):

        user = getattr(request, "user", None)

        if user.get("role") != "admin":
            return jsonify({"error": "Admin only"}), 403

        return f(*args, **kwargs)

    return decorated