from fastapi import FastAPI
from backend.api.routes import users

app = FastAPI(title="PyStack Market API", 
            description="API do ecommerce Pystack Market", 
            version="1.0.0"
            )

app.include_router(users.router)

@app.get("/")
def home():
    return {"message": "Bem-vindo à API do Pystack Market!"}

