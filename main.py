from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Simple FastAPI")

# ----- простая модель запроса -----
class Item(BaseModel):
    name: str
    price: float

# ----- ручка проверки -----
@app.get("/")
def root():
    return {"status": "ok"}

# ----- GET с параметром пути -----
@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello, {name}!"}

# ----- POST с JSON телом -----
@app.post("/items")
def create_item(item: Item):
    return {"created": item.model_dump()}

# ----- простая "псевдо-авторизация" -----
@app.post("/auth/login")
def login(email: str, password: str):
    if email == "admin@example.com" and password == "1":
        return {"access_token": "fake-token", "token_type": "bearer"}
    return {"error": "invalid credentials"}



