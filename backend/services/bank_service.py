def get_accounts(cursor):
    cursor.execute("SELECT account_id, balance FROM Accounts")
    rows = cursor.fetchall()
    return [{"account_id": r[0], "balance": float(r[1])} for r in rows]


def deposit(cursor, conn, acc, amt):
    cursor.execute(
        "UPDATE Accounts SET balance = balance + ? WHERE account_id=?",
        (amt, acc)
    )
    cursor.execute(
        "INSERT INTO Transactions (account_id, type, amount) VALUES (?, 'deposit', ?)",
        (acc, amt)
    )
    conn.commit()


def transfer(cursor, conn, sender, receiver, amt):
    cursor.execute(
        "UPDATE Accounts SET balance = balance - ? WHERE account_id=?",
        (amt, sender)
    )
    cursor.execute(
        "UPDATE Accounts SET balance = balance + ? WHERE account_id=?",
        (amt, receiver)
    )

    cursor.execute(
        "INSERT INTO Transactions (account_id, type, amount) VALUES (?, 'transfer_out', ?)",
        (sender, amt)
    )
    cursor.execute(
        "INSERT INTO Transactions (account_id, type, amount) VALUES (?, 'transfer_in', ?)",
        (receiver, amt)
    )

    conn.commit()


def get_transactions(cursor, acc_id):
    cursor.execute(
        "SELECT type, amount, date FROM Transactions WHERE account_id=?",
        (acc_id,)
    )
    rows = cursor.fetchall()
    return [
        {"type": r[0], "amount": float(r[1]), "date": str(r[2])}
        for r in rows
    ]