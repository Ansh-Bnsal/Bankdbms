import jwt
from functools import wraps
from flask import request, jsonify
from config import SECRET

def token_required(role=None):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization")

            if not auth_header:
                return jsonify({"msg": "Token missing"}), 401

            try:
                token = auth_header.split(" ")[1]  # remove "Bearer"
                data = jwt.decode(token, SECRET, algorithms=["HS256"])
            except:
                return jsonify({"msg": "Invalid token"}), 401

            # role check (safe)
            if role is not None and data.get("role") != role:
                return jsonify({"msg": "Unauthorized"}), 403

            return f(*args, **kwargs)

        return wrapper
    return decorator