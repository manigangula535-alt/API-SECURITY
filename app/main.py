from fastapi import FastAPI
from app.routes.student import router as student_router
from app.routes.login import router as login_router


app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Student API"}

# Include routes
app.include_router(login_router)
app.include_router(student_router)