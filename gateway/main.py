from fastapi import FastAPI
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

USER_URL = os.getenv("USER_SERVICE_URL")
PRODUCT_URL = os.getenv("PRODUCT_SERVICE_URL")

@app.get("/dashboard")
def dashboard():

    users = requests.get(
        f"{USER_URL}/users"
    ).json()

    products = requests.get(
        f"{PRODUCT_URL}/products"
    ).json()

    return {
        "users": users,
        "products": products
    }