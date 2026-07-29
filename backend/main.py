from fastapi import FastAPI

from backend.api.routes import users, auth, products, categories, cart, orders, payments, admin

app = FastAPI(
    title="PyStack Market API",
    description="API do ecommerce Pystack Market",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(categories.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(payments.router)
app.include_router(admin.router)

@app.get("/")
def home():
    return {
        "message": "Bem-vindo à API do PyStack Market!"
    }
