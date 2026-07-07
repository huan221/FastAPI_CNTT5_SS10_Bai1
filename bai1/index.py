from fastapi import FastAPI, status, HTTPException

app = FastAPI()

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    db = SessionLocal()
    try:
        new_product = ProductModel(
            sku=product.sku,
            name=product.name,
            price=product.price
        )
        
        db.add(new_product)
        db.commit()              
        db.refresh(new_product)  
        
        return {
            "message": "Product created successfully",
            "data": {
                "id": new_product.id,
                "sku": new_product.sku,
                "name": new_product.name
            }
        }
    
    except Exception as e:
        db.rollback() 
        raise HTTPException(status_code=500, detail=str(e))
    
    finally:
        db.close() 