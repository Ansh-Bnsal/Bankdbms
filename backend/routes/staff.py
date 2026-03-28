from flask import Blueprint, request, jsonify
from middleware.auth_middleware import token_required
from services.bank_service import transfer

staff_bp = Blueprint('staff', __name__)

@staff_bp.route('/transfer', methods=['POST'])
@token_required(role="staff")
def transfer_api():
    from app import get_db_connection

    conn = get_db_connection()
    cursor = conn.cursor()

    data = request.json
    transfer(cursor, conn, data['from'], data['to'], data['amount'])

    return jsonify({"msg": "Transferred"})