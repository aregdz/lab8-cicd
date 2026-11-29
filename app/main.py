from fastapi import FastAPI

app = FastAPI(title="Lab 8 Docker CI/CD")


@app.get("/")
def home():
    return {"message": "Lab 8 Docker image is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
