from fastapi import FastAPI

app = FastAPI(title="Simple FastAPI App", version="1.0.0")


@app.get("/")
def health_check():
    return {"status": "ok", "message": "FastAPI is running on Render"}


@app.get("/greet")
def greet():
    name = "Render"
    return {"message": f"Hello, {name}!"}


@app.get("/say")
def say():
    return {"message": "i said from render"}
