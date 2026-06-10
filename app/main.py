from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional
import uuid

app = FastAPI(
    title="User Profile Microservice",
    description="A simple REST API for managing user profiles",
    version="1.0.0"
)

# In-memory store
db: dict = {}


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    bio: Optional[str] = None


class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    bio: Optional[str] = None


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "user-profile-microservice", "version": "1.0.0"}


@app.post("/users", response_model=UserResponse, status_code=201, tags=["Users"])
def create_user(user: UserCreate):
    user_id = str(uuid.uuid4())
    db[user_id] = {"id": user_id, **user.model_dump()}
    return db[user_id]


@app.get("/users/{user_id}", response_model=UserResponse, tags=["Users"])
def get_user(user_id: str):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return db[user_id]


@app.get("/users", tags=["Users"])
def list_users():
    return {"users": list(db.values()), "count": len(db)}


@app.put("/users/{user_id}", response_model=UserResponse, tags=["Users"])
def update_user(user_id: str, user: UserCreate):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    db[user_id] = {"id": user_id, **user.model_dump()}
    return db[user_id]


@app.delete("/users/{user_id}", tags=["Users"])
def delete_user(user_id: str):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    del db[user_id]
    return {"message": "User deleted successfully"}
