from fastapi import FastAPI

app = FastAPI(
    title="DevOps Cloud API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "DevOps Cloud API Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/status")
def status():
    return {
        "application": "online",
        "version": "1.0.0"
    }