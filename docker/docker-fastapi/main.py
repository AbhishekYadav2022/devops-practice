from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Docker!"}

@app.get("/users")
def users():
    return {
        "users": ["Abhishek", "Rahul", "Amit"]
    }
