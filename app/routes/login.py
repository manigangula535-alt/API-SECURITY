from fastapi import APIRouter, HTTPException
from jose import jwt
import time
from app.config import SECRET_KEY, ALGORITHM

router = APIRouter()

# Dummy user
USER = {
    "username": "admin",
    "password": "admin123"
}

@router.post("/login")
def login(username: str, password: str):
    if username == USER["username"] and password == USER["password"]:
        payload = {
            "sub": username,
            "exp": time.time() + 3600
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
        return {"access_token": token}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")