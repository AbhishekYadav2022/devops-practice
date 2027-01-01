from fastapi import FastAPI  # pyright: ignore[reportMissingImports]

app = FastAPI(title="FastAPI Example")


@app.get("/")
def home():
    return {"message": "Hello from FastAPI!"}


@app.get("/health")
def health():
    return {"status": "ok"}
