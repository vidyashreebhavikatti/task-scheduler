from fastapi import FastAPI

app = FastAPI(title = "Task scheduler")

@app.get("/")
def home():
    return "scheduler is running"