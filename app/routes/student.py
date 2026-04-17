from fastapi import APIRouter, Depends
from app.security import verify_token

router = APIRouter()

students = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Alice"}
]

@router.get("/students")
def get_students(user=Depends(verify_token)):
    return {"students": students}