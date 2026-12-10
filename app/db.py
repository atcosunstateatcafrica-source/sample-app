from sqlalchemy import text


def get_account(cursor, account_id):
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (account_id,))
    return cursor.fetchone()


def ledger_for(session, account_id, month):
    query = text("SELECT * FROM ledger WHERE account_id = :acct AND month = :month")
    return session.execute(query, {"acct": account_id, "month": month})
