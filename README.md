# 📝 Task Management System

A full-stack, production-ready task management application designed with a focus on clean architecture, security, and scalability. 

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

### 1. Database Configuration
1. Open your local MySQL instance.
2. Create a new database for the project:
   ```sql
   CREATE DATABASE task_db;
   ```

3. Navigate to backend/database.py and update the SQLALCHEMY_DATABASE_URL with your local MySQL credentials:

Python
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/task_db"
2. Backend Setup
Open a terminal and navigate to the backend directory:

Bash
cd backend

# Create and activate a virtual environment
python -m venv venv

# On Windows: 
venv\Scripts\activate
# On Mac/Linux: 
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI server
uvicorn main:app --reload
The backend API will be available at: http://localhost:8000

Interactive API Docs (Swagger): http://localhost:8000/docs

3. Frontend Setup
Open a new terminal and navigate to the frontend directory:

Bash
cd frontend

# Install Node modules
npm install

# Start the React development server
npm run dev
The React application will be available at: http://localhost:5173

🏗️ Architecture & Scalability
This application is built with future growth in mind. For a detailed technical breakdown of the architectural decisions—including the use of asynchronous concurrency, stateless authentication, and database indexing—please refer to the SCALABILITY.md file.

📜 Logging
System activity, including server requests and authentication events, is tracked in the app.log file located within the backend directory.


