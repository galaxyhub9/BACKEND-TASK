from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import timedelta
import logging

# Local Module Imports
import models, schemas, auth
from database import engine, get_db

# ==========================================
# 1. LOGGING CONFIGURATION
# ==========================================
# Configured to capture system events and audit trails for production monitoring.
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ==========================================
# 2. CORE APP INITIALIZATION
# ==========================================
app = FastAPI(
    title="Intern Task API",
    description="Scalable REST API featuring JWT Authentication & Role-Based Access Control (RBAC)",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# ==========================================
# 3. MIDDLEWARE & SECURITY
# ==========================================
# CORS policy configuration to allow secure communication with the React frontend.
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database schema synchronization
models.Base.metadata.create_all(bind=engine)

# OAuth2 standard for token-based authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/login")

# ==========================================
# 4. API VERSIONING (v1 Router)
# ==========================================
# Utilizing APIRouter for professional versioning and modular code structure.
api_v1 = APIRouter(prefix="/api/v1")

# ==========================================
# 5. AUTHENTICATION DEPENDENCIES
# ==========================================
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """
    Decodes and validates the JWT token to identify the current authenticated user.
    Raises 401 Unauthorized if the token is invalid or the user does not exist.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = auth.jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except auth.JWTError:
        raise credentials_exception
        
    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

# ==========================================
# 6. USER & AUTHENTICATION ENDPOINTS
# ==========================================

@api_v1.post("/register", response_model=schemas.UserOut, tags=["Authentication"])
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Registers a new user with hashed credentials and a persistent profile."""
    logger.info(f"New registration attempt: {user.email}")
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_pwd = auth.get_password_hash(user.password)
    new_user = models.User(
        email=user.email,
        full_name=user.full_name, 
        hashed_password=hashed_pwd, 
        role=user.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@api_v1.post("/login", response_model=schemas.Token, tags=["Authentication"])
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Verifies credentials and issues a signed JWT access token."""
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        logger.warning(f"Unauthorized login attempt: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.email, "id": user.id, "role": user.role, "full_name": user.full_name},
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# ==========================================
# 7. TASK MANAGEMENT ENDPOINTS (CRUD)
# ==========================================

@api_v1.post("/tasks/", response_model=schemas.TaskOut, tags=["Tasks"])
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """Creates a new task associated with the authenticated user."""
    new_task = models.Task(**task.dict(), owner_id=current_user.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@api_v1.get("/tasks/", response_model=List[schemas.TaskOut], tags=["Tasks"])
def read_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """
    Retrieves tasks based on Role-Based Access Control (RBAC).
    Admins view all tasks; Users view only their personal records.
    """
    if current_user.role == "admin":
        tasks = db.query(models.Task).offset(skip).limit(limit).all()
    else:
        tasks = db.query(models.Task).filter(models.Task.owner_id == current_user.id).offset(skip).limit(limit).all()
    return tasks

@api_v1.put("/tasks/{task_id}", response_model=schemas.TaskOut, tags=["Tasks"])
def update_task(task_id: int, task_update: schemas.TaskUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """Updates task attributes after verifying ownership or admin status."""
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if db_task.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to modify this resource")
    
    if task_update.title:
        db_task.title = task_update.title
    if task_update.description:
        db_task.description = task_update.description
        
    db.commit()
    db.refresh(db_task)
    return db_task

@api_v1.delete("/tasks/{task_id}", tags=["Tasks"])
def delete_task(task_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """Permanently removes a task from the system."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to delete this resource")
        
    db.delete(task)
    db.commit()
    return {"message": "Task successfully deleted"}

# ==========================================
# 8. ROUTER REGISTRATION
# ==========================================
# Integrating the versioned router into the main application instance.
app.include_router(api_v1)