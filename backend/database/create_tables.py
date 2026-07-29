from backend.database.base import Base
from backend.database.session import engine

# importa todos os models
from backend.database.models import (
    User,
    Role,
    Product,
    Category,
    Cart,
    CartItem
)

print(Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

print("Tabelas criadas com sucesso!")
