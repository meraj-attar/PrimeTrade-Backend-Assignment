import os
from dotenv import load_dotenv


# Load environment variables from .env file
load_dotenv()


class Config:
    # PostgreSQL database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")

    # Disable unnecessary SQLAlchemy tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT secret key
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")