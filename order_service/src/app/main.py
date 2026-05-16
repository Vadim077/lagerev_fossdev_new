import os
from typing import Optional
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Order Service")

PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://127.0.0.1:8001")
DISCOUNT_SERVICE_URL = os.getenv("DISCOUNT_SERVICE_URL", "http://127.0.0.1:8003")

class OrderRequest(BaseModel):
    product_id: str
    quantity: int = Field(gt=0)
    promocode: Optional[str] = None

class OrderResponse(BaseModel):
    product_id: str
    quantity: int
    unit_price: float
    original_total: float
    discount_percent: float
    discount_amount: float
    final_total: float

class ProductFromService(BaseModel):
    id: str
    name: str
    price: float
    available: bool

class DiscountFromService(BaseModel):
    discount_percent: float
    reason: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "order-service"}

@app.post("/orders", response_model=OrderResponse)
async def create_order(order: OrderRequest) -> OrderResponse:
    product = await fetch_product(order.product_id)

    if not product.available:
        raise HTTPException(
            status_code=400,
            detail=f"Product '{order.product_id}' is not available",
        )

    discount_data = await fetch_discount(
        product_id=product.id,
        quantity=order.quantity,
        price=product.price,
        promo=order.promocode,
    )

    original_total = product.price * order.quantity
    discount_amount = original_total * (discount_data.discount_percent / 100)
    final_total = original_total - discount_amount

    return OrderResponse(
        product_id=product.id,
        quantity=order.quantity,
        unit_price=product.price,
        original_total=original_total,
        discount_percent=discount_data.discount_percent,
        discount_amount=discount_amount,
        final_total=final_total
    )


async def fetch_product(product_id: str) -> ProductFromService:
    url = f"{PRODUCT_SERVICE_URL}/products/{product_id}"
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get(url)
    except httpx.RequestError as exc:
        raise HTTPException(status_code=503, detail=f"Product service unavailable: {exc}")

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"Product '{product_id}' not found")

    if response.status_code >= 400:
        raise HTTPException(status_code=502, detail="Product service error")

    return ProductFromService.model_validate(response.json())

async def fetch_discount(product_id: str, quantity: int, price: float, promo: Optional[str]) -> DiscountFromService:
    url = f"{DISCOUNT_SERVICE_URL}/discounts/calculate"
    payload = {
        "product_id": product_id,
        "quantity": quantity,
        "unit_price": price,
        "promocode": promo,
    }
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.post(url, json=payload)
    except httpx.RequestError as exc:
        raise HTTPException(status_code=503, detail=f"Discount service unavailable: {exc}")

    if response.status_code >= 400:
        raise HTTPException(status_code=502, detail="Discount service error")

    return DiscountFromService.model_validate(response.json())