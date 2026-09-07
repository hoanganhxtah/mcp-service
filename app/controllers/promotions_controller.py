from fastapi import APIRouter, Query
from typing import Optional
from core.logger import setup_logger
from models.response_schema import PromotionsResponse
from services.promotions_service import get_promotions_service

router = APIRouter(tags=["Promotions"])
logger = setup_logger("promotions-controller")


@router.get(
    "/get-promotions",
    response_model=PromotionsResponse,
    summary="Lấy ưu đãi ngân hàng theo ngày đặc biệt",
    description=(
        "Trả về danh sách ưu đãi áp dụng cho ngày chỉ định (hoặc hôm nay).\n\n"
        "**Logic ngày đặc biệt:**\n"
        "- Ngày đôi (day == month, vd 1/1, 5/5, 12/12) → `shopping_voucher`\n"
        "- Ngày đuôi 5 (5, 15, 25 hàng tháng) → `savings` (tiết kiệm)\n"
        "- Ngày đầu tháng (1, 2, 3) → `loan` (vay ưu đãi)\n"
        "- Nhiều điều kiện cùng lúc → trả tất cả ưu đãi áp dụng\n"
        "- Ngày thường → danh sách rỗng"
    ),
)
async def get_promotions(
    date: Optional[str] = Query(
        None,
        description="Ngày cần tra cứu (YYYY-MM-DD). Nếu bỏ trống sẽ dùng ngày hôm nay (UTC+7).",
        example="2025-05-05",
    )
):
    logger.info("🎁 get-promotions called | date=%s", date)
    return get_promotions_service(date_str=date)
