import os

# Secrets come from the environment, never from the code
PAYSTACK_SECRET_KEY = os.environ["PAYSTACK_SECRET_KEY"]
DB_PASSWORD = os.getenv("DB_PASSWORD")
SESSION_IDLE_TIMEOUT = 900          # 15 minutes

DATABASE_URL = os.getenv("DATABASE_URL")
