from datetime import datetime
from zoneinfo import ZoneInfo

# Default timezone for the service (Vietnam)
VIETNAM_TZ = ZoneInfo("Asia/Ho_Chi_Minh")

# Mapping for Vietnamese weekdays
WEEKDAY_VI: dict[int, str] = {
    0: "Thứ Hai",
    1: "Thứ Ba",
    2: "Thứ Tư",
    3: "Thứ Năm",
    4: "Thứ Sáu",
    5: "Thứ Bảy",
    6: "Chủ Nhật",
}


def get_datetime_service() -> dict:
    """Trả về ngày giờ hiện tại theo UTC+7. Không cache."""
    now = datetime.now(tz=VIETNAM_TZ)
    return {
        "datetime": now.isoformat(),
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "timezone": "Asia/Ho_Chi_Minh",
        "weekday_vi": WEEKDAY_VI[now.weekday()],
    }
