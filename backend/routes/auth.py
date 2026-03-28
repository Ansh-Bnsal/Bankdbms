from flask import Blueprint, request, jsonify
import jwt, datetime
from config import SECRET

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    from app import get_db_connection

    conn = get_db_connection()
    cursor = conn.cursor()

    data = request.json

    cursor.execute(
        "SELECT password, role FROM Users WHERE email=?",
        (data['email'],)
    )
    row = cursor.fetchone()

    if row and data['password'] == row[0]:
        token = jwt.encode({
            "role": row[1],
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
        }, SECRET, algorithm="HS256")

        return jsonify({"token": token, "role": row[1]})

    return jsonify({"msg": "Invalid login"}), 401