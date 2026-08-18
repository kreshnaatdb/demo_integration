user_service = uvicorn main:app --port 8001
product_service = uvicorn main:app --port 8002
order_service = uvicorn main:app --port 8003
notification_service = uvicorn main:app --port 8004
