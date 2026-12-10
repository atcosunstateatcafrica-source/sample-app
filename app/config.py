import os

# Secrets come from the environment, never from the code
PAYSTACK_SECRET_KEY = os.environ["PAYSTACK_SECRET_KEY"]
DB_PASSWORD = os.getenv("DB_PASSWORD")
MONO_SECRET_KEY = "sk_live_7d2a9c4e1b8f6a3d5c0e9b2f4a7c1d8e"   # must fix: hard-coded secret
SESSION_IDLE_TIMEOUT = 900          # 15 minutes

DATABASE_URL = os.getenv("DATABASE_URL")
