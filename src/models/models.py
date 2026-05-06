from pydantic import BaseModel

# schema model type check (req/res)
class ProductBase(BaseModel):
    name: str
    description: str
    price: float
    quantity: int

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id:int

    model_config = {
    "from_attributes": True
}

# class Products:
#     id: int
#     name: str
#     description: str
#     price: float
#     quantity: int
#     def __init__ (self, id:int, name: str, description:str, price: float, quantity:int):
#         self.id=id
#         self.name=name
#         self.description=description
#         self.price=price
#         self.quantity=quantity