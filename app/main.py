from fastapi import FastAPI
from app.models import RegisterRequest
from app.database import  get_db, init_db
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {
        "status": "OK"
    }

@app.get("/info")
def info():
    return {
        "app": "rate-limiter",
        "version" : "1.0.0",
        "author" : "furyfist"
    }

@app.post("/register")
def register(data: RegisterRequest):
    return {
        "username": data.username,
        "message": "user registered successfully"
    }