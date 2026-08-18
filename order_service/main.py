from fastapi import FastAPI

app = FastAPI()



@app.get("/")
def root():
    return {"message": "Orderdetails_display"}


@app.post("/orders")
def create_order():

    return {
        "message": "Order Created"
    }