from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_cors import CORS


# Database object
db = SQLAlchemy()

# Password hashing object
bcrypt = Bcrypt()

# JWT authentication object
jwt = JWTManager()

# Cross-Origin Resource Sharing
cors = CORS()