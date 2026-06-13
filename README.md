# 🚀 PrimeTrade Backend Developer Assignment

A secure, scalable, and production-style REST API built using Flask and PostgreSQL. This project implements JWT Authentication, Role-Based Access Control (RBAC), and complete Task Management functionality following clean backend architecture principles.

---

# 📌 Project Overview

PrimeTrade Backend is designed to demonstrate modern backend development practices including secure authentication, authorization, database management, RESTful API design, and modular project architecture.

---

# ✨ Features

## 🔐 Authentication & Authorization

- User Registration
- Secure User Login
- Password Hashing using Bcrypt
- JWT Token-Based Authentication
- Role-Based Access Control (Admin & User)
- Protected API Routes
- Default Admin Creation Script

---

## 📝 Task Management

Authenticated users can:

- Create new tasks
- View all their tasks
- View a single task
- Update existing tasks
- Delete tasks

---

## 🛡 Security Features

- Encrypted password storage
- JWT authentication and authorization
- Role-based access control (RBAC)
- Environment variables for sensitive data
- Input validation
- Consistent error handling
- Proper HTTP status codes

---

# ⚙ Technology Stack

## Backend Technologies

- Python
- Flask
- Flask SQLAlchemy
- Flask JWT Extended
- Flask Bcrypt
- Flask CORS

## Database

- PostgreSQL
- SQLAlchemy ORM

## API Testing

- Postman

## Frontend

Frontend integration can be added in the future using React.js or any JavaScript framework.

---

# 🏗 Professional Project Structure

```
PrimeTrade-Backend-Assignment/
│
├── backend/
│   │
│   ├── models/
│   │   ├── user_model.py
│   │   └── task_model.py
│   │
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── task_routes.py
│   │   └── admin_routes.py
│   │
│   ├── middleware/
│   │   └── role_required.py
│   │
│   ├── utils/
│   │   ├── validators.py
│   │   └── responses.py
│   │
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── create_admin.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│
├── docs/
│
├── .gitignore
│
└── README.md
```

---

# 🔄 API Workflow

```
Client / Frontend
        ↓
Flask Routes
        ↓
Authentication & Middleware
        ↓
Models
        ↓
SQLAlchemy ORM
        ↓
PostgreSQL Database
```

---

# 🚀 Getting Started

## 1. Clone Repository

```bash
git clone <repository-url>
```

---

## 2. Navigate to Backend Directory

```bash
cd PrimeTrade-Backend-Assignment/backend
```

---

## 3. Create Virtual Environment

```bash
python -m venv venv
```

---

## 4. Activate Virtual Environment

### Windows

```powershell
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 6. Configure Environment Variables

Create a `.env` file inside the backend directory:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/primetrade_db

JWT_SECRET_KEY=your_secret_key
```

---

## 7. Run the Flask Server

```bash
python app.py
```

Server will run on:

```
http://127.0.0.1:5000
```

---

# 👑 Create Default Admin

Run the following command:

```bash
python create_admin.py
```

Default Admin Credentials:

```
Email: admin@primetrade.com
Password: Admin123
```

---

# 📚 API Endpoints

## Authentication APIs

| Method | Endpoint | Description |
|-------|----------|-------------|
| POST | `/api/v1/auth/register` | Register a new user |
| POST | `/api/v1/auth/login` | Login and receive JWT token |

---

## Task Management APIs

| Method | Endpoint | Description |
|-------|----------|-------------|
| POST | `/api/v1/tasks/` | Create a new task |
| GET | `/api/v1/tasks/` | Get all user tasks |
| GET | `/api/v1/tasks/<id>` | Get a single task |
| PUT | `/api/v1/tasks/<id>` | Update a task |
| DELETE | `/api/v1/tasks/<id>` | Delete a task |

---

## Admin APIs

| Method | Endpoint | Description |
|-------|----------|-------------|
| GET | `/api/v1/admin/users` | Get all users (Admin only) |

---

# 🧪 API Testing

All APIs can be tested using Postman. A Postman Collection can be included inside the `docs` directory for easy API testing and demonstration.

---

# 📈 Scalability Considerations

This application can be enhanced further with:

- Docker containerization
- Automated testing with PyTest
- Swagger/OpenAPI documentation
- CI/CD pipelines
- Redis caching
- Cloud deployment
- Rate limiting
- Refresh JWT tokens

---

# 🎯 Backend Development Best Practices Implemented

- Clean modular architecture
- Separation of concerns
- RESTful API design
- Secure password hashing
- JWT-based authentication
- Role-based authorization
- Centralized response handling
- Input validation
- Environment-based configuration
- Database ORM usage

---

# 👨‍💻 Author

**Meraj Attar**

Backend Developer Internship Assignment

---

# ⭐ Conclusion

This project demonstrates a professional Flask backend architecture with secure authentication, authorization, database integration, and scalable API design practices suitable for real-world backend applications.