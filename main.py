from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# одключение статических файлов (если есть папка static)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return {"message": "урсовая работа по разработке API"}

@app.get("/docs")
def get_docs():
    return {"docs": "http://127.0.0.1:8000/docs"}
