from pydantic import BaseModel, EmailStr
from typing import Optional, List

# ==========================================
# USER SCHEMAS (Identity & Access)
# ==========================================

class UserCreate(BaseModel):
    """Data transfer object for user registration."""
    email: EmailStr
    full_name: str
    password: str
    role: Optional[str] = "user" # Standardized role assignment

class UserOut(BaseModel):
    """Public user profile schema; excludes sensitive credentials."""
    id: int
    email: EmailStr
    full_name: Optional[str]
    role: str

    class Config:
        from_attributes = True # Enables ORM compatibility (SQLAlchemy to Pydantic)

class Token(BaseModel):
    """Schema for JWT authentication response."""
    access_token: str
    token_type: str

# ==========================================
# TASK SCHEMAS (Resource Management)
# ==========================================

class TaskBase(BaseModel):
    """Base attributes shared across task-related schemas."""
    title: str
    description: Optional[str] = None

class TaskCreate(TaskBase):
    """Schema for creating a new task record."""
    pass

class TaskUpdate(BaseModel):
    """
    Schema for partial updates. 
    Fields are optional to allow flexible 'patch' operations.
    """
    title: Optional[str] = None
    description: Optional[str] = None

class TaskOut(TaskBase):
    """Task response schema including system-generated identifiers."""
    id: int
    owner_id: int

    class Config:
        from_attributes = True