from fastapi import APIRouter
from core.logger import setup_logger
from models.response_schema import DatetimeResponse
from services.datetime_service import get_datetime_service

router = APIRouter(tags=["Datetime"])
logger = setup_logger("datetime-controller")


@router.get(
    "/get-datetime",
    response_model=DatetimeResponse,
    summary="Lấy ngày giờ hiện tại (UTC+7)",
    description=(
        "Trả về ngày giờ thực tế theo múi giờ Việt Nam (Asia/Ho_Chi_Minh, UTC+7). "
        "Bao gồm datetime ISO 8601, date YYYY-MM-DD, time HH:MM:SS, timezone, "
        "và tên thứ trong tuần bằng tiếng Việt."
    ),
)
async def get_datetime():
    logger.info("📅 get-datetime called")
    return get_datetime_service()
