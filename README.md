# 📝 Task Management System

A full-stack, production-ready task management application designed with a focus on clean architecture, security, and scalability. 

## Working 


https://github.com/user-attachments/assets/627541a7-e8eb-41d2-b8d2-4fbfada5d768



## 🚀 Features
* **Secure Authentication**: User registration and login utilizing Bcrypt password hashing and stateless JSON Web Tokens (JWT).
* **CRUD Operations**: Complete Create, Read, Update, and Delete functionality for task management.
* **Role-Based Access Control (RBAC)**: Distinct permissions ensuring users only access their authorized data.
* **API Versioning**: Scalable RESTful API design standardizing all endpoints under `/api/v1/`.
* **Interactive Documentation**: Auto-generated Swagger UI for easy API testing and review.

## 🛠️ Tech Stack
* **Frontend**: React.js, Axios, React Router
* **Backend**: Python, FastAPI, SQLAlchemy (ORM)
* **Database**: MySQL
* **Security**: JWT (python-jose), Passlib (Bcrypt)

---

## 📦 Local Setup & Installation

### Prerequisites
* Python 3.10+
* Node.js (v18+)
* MySQL Server running locally

### 1. Backend Setup
```
cd backend

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate
venv/bin/activate
pip install -r requirements.txt
```
#### Start the FastAPI server
```
uvicorn main:app --reload
```

- The backend API will be available at: http://localhost:8000

- Interactive API Docs (Swagger): http://localhost:8000/docs

### 2. Frontend Setup

```
cd frontend
npm install
npm run dev
```
### 2. Database Setup

- Navigate to backend/database.py
- Change credientials to your local MySQL
- ```
  SQLALCHEMY_DATABASE_URL = "mysql+pymysql://YOUR_USERNAME:YOUR_PASSWORD@localhost:3306/primetrade_db"
  ```
--- 

## Architecture & Scalability
This application was built with future growth in mind. For a detailed technical breakdown of the architectural decisions—including the use of asynchronous concurrency, stateless authentication, and database indexing—please refer to the SCALABILITY.md file.
