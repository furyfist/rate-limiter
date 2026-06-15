from fastapi import FastAPI

app = FastAPI()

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

