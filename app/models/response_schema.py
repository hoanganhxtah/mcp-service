from pydantic import BaseModel
from typing import List, Optional


# ── get_datetime ──────────────────────────────────────────────────────────────

class DatetimeResponse(BaseModel):
    datetime: str           # ISO 8601 với offset +07:00
    date: str               # YYYY-MM-DD
    time: str               # HH:MM:SS
    timezone: str           # "Asia/Ho_Chi_Minh"
    weekday_vi: str         # "Thứ Hai" ... "Chủ Nhật"


# ── get_promotions ────────────────────────────────────────────────────────────

class PromotionItem(BaseModel):
    type: str               # shopping_voucher | savings | loan
    description: str
    details: str


class PromotionsResponse(BaseModel):
    date: str               # YYYY-MM-DD
    promotions: List[PromotionItem]
    total_promotions: int


# ── get_card_offers ───────────────────────────────────────────────────────────

class CardOffer(BaseModel):
    category: str
    description: str


class CardOffersResponse(BaseModel):
    card_type: str
    card_name: str
    offers: List[CardOffer]
    valid_until: str        # YYYY-MM-DD
