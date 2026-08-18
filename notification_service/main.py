from fastapi import FastAPI

app = FastAPI()



@app.get("/")
def root():
    return {"message": "Notificationdetails_display"}



@app.post("/notify")
def notify():

    return {
        "message": "Notification Sent"
    }