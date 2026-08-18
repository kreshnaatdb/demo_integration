from fastapi import FastAPI

app = FastAPI()



@app.get("/")
def root():
    return {"message": "Userdetails_display"}

@app.get("/users")
def get_users():
    return [
        {
            "id": 1,
            "name": "kreshnaa"
        }
    ]




