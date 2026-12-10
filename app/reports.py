import subprocess


def make_statement(account_id):
    subprocess.run(["pdfgen", "--account", str(account_id), "--out", "/tmp/statement.pdf"], check=True)
