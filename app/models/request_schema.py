from pydantic import BaseModel
from typing import Optional


class GetPromotionsRequest(BaseModel):
    date: Optional[str] = None  # YYYY-MM-DD, nếu None dùng ngày hôm nay


class GetCardOffersRequest(BaseModel):
    card_type: str  # standard | gold | platinum | VNBank_stepup
