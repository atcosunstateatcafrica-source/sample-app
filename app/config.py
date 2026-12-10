import os

PAYSTACK_SECRET_KEY = "sk_live_4b7e1c9a2d8f3e6b5a0c7d9e1f2a3b4c"   # problem 1
DB_PASSWORD = "Kobo$ecret2026!"                                   # problem 2
SESSION_IDLE_TIMEOUT = 3600                                        # problem 3

DATABASE_URL = os.getenv("DATABASE_URL")
