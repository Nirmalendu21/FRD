from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI deployed on Render 🚀"}

@app.get("/recruitment/{name}")
def recruitment(name: str):
    return {"message": f"Hello {name}, welcome to recruitment API"}