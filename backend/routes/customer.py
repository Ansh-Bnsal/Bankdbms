from flask import Blueprint, request, jsonify
from middleware.auth_middleware import token_required

customer_bp = Blueprint('customer', __name__)

accounts_data = [
    {"account_id": 1, "balance": 7500},
    {"account_id": 2, "balance": 7500}
]

transactions_data = []

@customer_bp.route('/accounts', methods=['GET'])
@token_required()
def get_accounts():
    return jsonify(accounts_data)

@customer_bp.route('/deposit', methods=['POST'])
@token_required()
def deposit():
    data = request.get_json()
    acc_id = data.get("account_id")
    amount = data.get("amount")

    for acc in accounts_data:
        if acc["account_id"] == acc_id:
            acc["balance"] += amount

            transactions_data.append({
                "account_id": acc_id,
                "type": "DEPOSIT",
                "amount": amount
            })

            return jsonify({"msg": "Deposit successful"})

    return jsonify({"error": "Account not found"}), 404

@customer_bp.route('/transfer', methods=['POST'])
@token_required()
def transfer():
    data = request.get_json()

    from_acc = data.get("from_account")
    to_acc = data.get("to_account")
    amount = data.get("amount")

    sender = None
    receiver = None

    for acc in accounts_data:
        if acc["account_id"] == from_acc:
            sender = acc
        if acc["account_id"] == to_acc:
            receiver = acc

    if not sender or not receiver:
        return jsonify({"error": "Account not found"}), 404

    if sender["balance"] < amount:
        return jsonify({"error": "Insufficient balance"}), 400

    sender["balance"] -= amount
    receiver["balance"] += amount

    transactions_data.append({
        "account_id": from_acc,
        "type": "TRANSFER OUT",
        "amount": amount
    })

    transactions_data.append({
        "account_id": to_acc,
        "type": "TRANSFER IN",
        "amount": amount
    })

    return jsonify({"msg": "Transfer successful"})


@customer_bp.route('/transactions/<int:acc_id>', methods=['GET'])
@token_required()
def get_transactions(acc_id):
    result = [t for t in transactions_data if t["account_id"] == acc_id]
    return jsonify(result)