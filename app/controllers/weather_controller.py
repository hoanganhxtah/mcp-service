from typing import Annotated

from fastapi import APIRouter, HTTPException, Query

from services.weather_service import get_weather_service

router = APIRouter(tags=["Weather"])


@router.get(
    "/weather", operation_id="get_weather", summary="Lấy thời tiết và dự báo từ Open-Meteo",
    description=(
        "Tra thời tiết hiện tại, dự báo theo giờ và theo ngày cho 1–7 ngày từ hôm nay tại địa điểm. "
        "Truyền location (tên thành phố) hoặc cặp latitude/longitude. country_code mặc định VN. "
        "Nếu needs_location, hỏi người dùng chọn địa điểm rồi gọi lại bằng tọa độ được trả về. "
        "Dữ liệu có múi giờ, đơn vị đo và nguồn để trích dẫn."
    ),
)
async def get_weather(
    location: Annotated[str | None, Query(min_length=2, max_length=150)] = None,
    latitude: Annotated[float | None, Query(ge=-90, le=90)] = None,
    longitude: Annotated[float | None, Query(ge=-180, le=180)] = None,
    country_code: Annotated[str, Query(pattern=r"^[A-Za-z]{2}$")] = "VN",
    forecast_days: Annotated[int, Query(ge=1, le=7)] = 3,
):
    if (latitude is None) != (longitude is None):
        raise HTTPException(422, "Cần cung cấp cả latitude và longitude.")
    if latitude is None and (not location or len(location.strip()) < 2):
        raise HTTPException(422, "Cần tên địa điểm hoặc cặp tọa độ.")
    return await get_weather_service(location, latitude, longitude, country_code, forecast_days)
