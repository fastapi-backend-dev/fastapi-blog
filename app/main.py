from fastapi import FastAPI

app = FastAPI(
    title="FastAPI Blog",
    description="A blog application built using FastAPI",
    version="0.1.0",
)


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Blog"}