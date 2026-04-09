# CONFIG FILE

import os

# DATABASE CONFIG
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

# JWT CONFIG
JWT_SECRET = "super-secret-key"
JWT_ALGO = "HS256"
JWT_EXP_SECONDS = 3600