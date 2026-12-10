from sqlalchemy import text


def get_account(cursor, account_id):
    cursor.execute(f"SELECT * FROM accounts WHERE id = '{account_id}'")      # problem 7
    return cursor.fetchone()


def ledger_for(session, account_id, month):
    query = text("SELECT * FROM ledger WHERE account_id = {} AND month = '{}'".format(account_id, month))  # problem 8
    return session.execute(query)
