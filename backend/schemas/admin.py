from pydantic import BaseModel



class UpdateStock(BaseModel):
    stock: int


class UpdatePrice(BaseModel):
    price: float
