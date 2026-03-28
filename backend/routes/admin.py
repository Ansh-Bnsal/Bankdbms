from flask import Blueprint, request, jsonify
from middleware.auth_middleware import token_required
from services.bank_service import deposit

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/deposit', methods=['POST'])
@token_required(role="admin")
def deposit_api():
    from app import get_db_connection

    conn = get_db_connection()
    cursor = conn.cursor()

    data = request.json
    deposit(cursor, conn, data['acc_no'], data['amount'])

    return jsonify({"msg": "Deposited"})