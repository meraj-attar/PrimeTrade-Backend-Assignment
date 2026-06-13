from app import app
from extensions import db, bcrypt
from models.user_model import User


def create_admin():

    with app.app_context():

        # Check if admin already exists
        admin = User.query.filter_by(
            email="admin@primetrade.com"
        ).first()

        if admin:
            print("Admin already exists!")
            return


        # Hash admin password
        hashed_password = bcrypt.generate_password_hash(
            "Admin123"
        ).decode("utf-8")


        # Create admin user
        admin = User(
            name="PrimeTrade Admin",
            email="admin@primetrade.com",
            password=hashed_password,
            role="admin"
        )


        db.session.add(admin)
        db.session.commit()

        print("Admin created successfully!")
        print("Email: admin@primetrade.com")
        print("Password: Admin123")


if __name__ == "__main__":
    create_admin()