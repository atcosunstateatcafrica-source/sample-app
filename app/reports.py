import os


def make_statement(account_id):
    os.system(f"pdfgen --account {account_id} --out /tmp/statement.pdf")   # problem 14
