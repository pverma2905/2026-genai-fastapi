from fastapi import FastAPI, Request
from pydantic import BaseModel
from dtos import ProductDTO,ProductUpdateDTO

from mockData import products
app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Hello World"}

@app.get("/products")
def get_products():
    return products

# params
@app.get("/product/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found"}

# query params
@app.get("/greet")
def greet(name: str):
    return {"message": f"Hello, {name}!"}

@app.get("/greet1")
def greet(request: Request):
    name = request.query_params.get("name")
    return {"message": f"Hello, {name}!"}

@app.post("/create-product")
def create_product(data: ProductDTO):
    product = data.model_dump()
    products.append(product)
    return {
        "message": "Product created successfully",
        "product": product
        }

@app.put("/update-product/{product_id}")
def update_product(product_id: int, data: ProductUpdateDTO):
    for index, product in enumerate(products):
        if product.get("id") == product_id:
            products[index]= data.model_dump()

            return {
                "message": "Product updated successfully",
                "product": data
            }

    return {"error": "Product not found"}


@app.delete("/delete-product/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product.get("id") == product_id:
            del products[index]
            return {
                "message": "Product deleted successfully",
                "product": product
            }

    return {"error": "Product not found"}