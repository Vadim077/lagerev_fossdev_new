from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel, Filed

app = FastAPI(title="Discount Service")

class DiscountRequest(BaseModel):
    product_id: str
    quantity: int
    unit_price: float
    promocode: Optional[str] = None

class DiscountResponse(BaseModel):
    discount_percent: float
    reason: str

@app.get("/health")

def health():
    return {"status": "ok",
            "service": "discount-service"}

@app.post("/discount/calculate", response_model=DiscountResponse)
def calculate_discount(request: DiscountRequest):
    percent = 0.0
    reason = 'No discount applied'

    if request.promo_code == "STUDENT10":
        percent = 10.0
        reason = "Student promo code"
    
    elif request.quantity >= 10:
        percent = 15.0
        reason = "Bulk order discount"

    return DiscountResponse(discount_percent=percent, reason=reason)