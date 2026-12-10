from fastapi import APIRouter, Path
from core.logger import setup_logger
from models.response_schema import CardOffersResponse
from services.card_offers_service import get_card_offers_service, VALID_CARD_TYPES

router = APIRouter(tags=["Card Offers"])
logger = setup_logger("card-offers-controller")


@router.get(
    "/get-card-offers/{card_type}",
    response_model=CardOffersResponse,
    summary="Lấy ưu đãi theo loại thẻ tín dụng VNBank",
    description=(
        "Trả về danh sách ưu đãi hiện hành của loại thẻ tín dụng VNBank chỉ định.\n\n"
        "**Loại thẻ hợp lệ:**\n"
        "- `standard` — VNBank Standard Credit Card\n"
        "- `gold` — VNBank Gold Credit Card\n"
        "- `platinum` — VNBank Platinum Credit Card\n"
        "- `VNBank_stepup` — VNBank StepUp Mastercard\n\n"
        "Ưu đãi là mock data phản ánh phân cấp thực tế: platinum > gold > standard."
    ),
)
async def get_card_offers(
    card_type: str = Path(
        ...,
        description="Loại thẻ tín dụng",
        example="VNBank_stepup",
        json_schema_extra={"enum": sorted(VALID_CARD_TYPES)},
    )
):
    logger.info("💳 get-card-offers called | card_type=%s", card_type)
    return get_card_offers_service(card_type=card_type)
