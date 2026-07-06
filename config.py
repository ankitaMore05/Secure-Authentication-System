"""
Configuration Settings
Environment variables .env फाईल मधून load होतात (security साठी hardcode करू नये)
"""

import os
from datetime import timedelta
from dotenv import load_dotenv

# .env फाईल load करणे
load_dotenv()

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Secret keys (production मध्ये नक्की .env वापरा, इथे hardcode करू नका)
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "jwt-dev-secret-change-in-production")

    # Database configuration (SQLite - development साठी, Production मध्ये PostgreSQL वापरा)
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{os.path.join(basedir, 'instance', 'auth.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT Token Settings
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)      # Access token 1 तास valid
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)     # Refresh token 30 दिवस valid
    JWT_TOKEN_LOCATION = ["headers"]
    JWT_HEADER_NAME = "Authorization"
    JWT_HEADER_TYPE = "Bearer"

    # Password policy
    MIN_PASSWORD_LENGTH = 8
