from flask import Flask
from config import Config
from extensions import db, bcrypt, jwt, cors

# Import models so SQLAlchemy can detect tables
from models.user_model import User
from models.task_model import Task

# Import API routes
from routes.auth_routes import auth_bp
from routes.task_routes import task_bp
from routes.admin_routes import admin_bp

def create_app():
    app = Flask(__name__)

    # Load environment configuration
    app.config.from_object(Config)

    # Initialize Flask extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    cors.init_app(app)

    # Register API Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)
    app.register_blueprint(admin_bp)

    # Create database tables
    with app.app_context():
        db.create_all()
        print("Database tables created successfully")

    # Health check API
    @app.route("/")
    def home():
        return {
            "message": "PrimeTrade Backend API is running successfully 🚀",
            "status": "success",
            "version": "v1.0"
        }, 200

    return app


# Create Flask application instance
app = create_app()


# Run development server
if __name__ == "__main__":
    app.run(debug=True)