from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from src.database.database import SessionLocal, engine
from src.models.models import Product, ProductCreate
import src.schemas.dbmodels as dbmodels

app = FastAPI();
dbmodels.Base.metadata.create_all(bind=engine)


# !db connection 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# !first program 
@app.get("/")
def firstProgram():
    return {"message": "This is python program"}

# !add a product 
@app.post("/create-product", response_model=Product)
def createProduct(product:ProductCreate, db:Session = Depends(get_db)):
    db_product = dbmodels.ProductDB(
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# !get all product 
@app.get("/all-product", response_model=List[Product])
def getProducts(db: Session = Depends(get_db)):
    # db = SessionLocal();
    products = db.query(dbmodels.ProductDB).all()
    return products

# !get single product 
@app.get("/product/{id}")
def getProductById(id:int, db:Session = Depends(get_db)):
    return db.query(dbmodels.ProductDB).filter(dbmodels.ProductDB.id == id).first()

# !update a product 
@app.put("/update-product/{id}", response_model=Product)
def updateProduct(
    id: int,
    updated_product: ProductCreate,
    db: Session = Depends(get_db)
):
    #find product
    product = db.query(dbmodels.ProductDB).filter(
        dbmodels.ProductDB.id == id
    ).first()

    #check product exists or not
    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    # update fields
    product.name = updated_product.name
    product.description = updated_product.description
    product.price = updated_product.price
    product.quantity = updated_product.quantity

    #save changes and refresh
    db.commit()
    db.refresh(product)

    return product


# !delete a product 
@app.delete("/delete-product/{id}")
def deleteProduct(
    id:int,
    db:Session=Depends(get_db)
):
    #find product
    product = db.query(dbmodels.ProductDB).filter(
        dbmodels.ProductDB.id == id
    ).first()

    #check product exists
    if not product:
        raise HTTPException(
            status_code=404,
            details="Product not found"
        )
    # delete product and save
    db.delete(product)

    db.commit()

    return {
        "message": "Product deleted successfully"
    }


