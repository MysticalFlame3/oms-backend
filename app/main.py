from fastapi import FastAPI

from app.api.v1.orders import router as orders_router

app = FastAPI(title="Order Management System")

app.include_router(orders_router)


@app.get("/health")
async def health():
    return {"status": "ok"}
