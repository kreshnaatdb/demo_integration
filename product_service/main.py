from fastapi import FastAPI

app = FastAPI()



@app.get("/")
def root():
    return {"message": "Productdetails_display"}


@app.get("/products")
def products():
    return [
        {
            "id": 101,
            "name": "Laptop",
            "price": 50000
        }
    ]