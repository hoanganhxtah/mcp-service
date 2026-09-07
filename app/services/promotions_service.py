import re
from datetime import date, datetime
from zoneinfo import ZoneInfo
from fastapi import HTTPException

VIETNAM_TZ = ZoneInfo("Asia/Ho_Chi_Minh")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

_PROMOTION_DETAILS: dict[str, dict[str, str]] = {
    "shopping_voucher": {
        "description": "Ưu đãi ngày đôi: Voucher mua sắm giảm giá đặc biệt",
        "details": "Giảm đến 20% tại các đối tác thương mại. Áp dụng khi thanh toán bằng thẻ VNBank. Tối đa 500.000 VNĐ/giao dịch.",
    },
    "savings": {
        "description": "Ưu đãi ngày 5: Lãi suất tiết kiệm tăng thêm",
        "details": "Tăng thêm 0.5%/năm cho kỳ hạn 1–6 tháng khi gửi mới trong ngày. Áp dụng số dư từ 10 triệu VNĐ.",
    },
    "loan": {
        "description": "Ưu đãi đầu tháng: Lãi suất vay ưu đãi",
        "details": "Giảm 1%/năm cho hồ sơ vay tiêu dùng và vay mua nhà nộp trong ngày 1–3 hàng tháng. Áp dụng năm đầu tiên.",
    },
}


def classify_day(d: date) -> list[str]:
    """Pure function: ngày → danh sách loại ưu đãi áp dụng."""
    result: list[str] = []
    if d.day == d.month:           # Double_Day
        result.append("shopping_voucher")
    if d.day % 10 == 5:            # Day_5
        result.append("savings")
    if d.day in {1, 2, 3}:        # Month_Start
        result.append("loan")
    return result


def get_promotions_service(date_str: str | None = None) -> dict:
    """Trả về ưu đãi cho ngày chỉ định (hoặc hôm nay nếu date_str là None)."""
    if date_str is None:
        today = datetime.now(tz=VIETNAM_TZ).date()
    else:
        if not _DATE_RE.match(str(date_str)):
            raise HTTPException(
                status_code=400,
                detail=f"date phải đúng định dạng YYYY-MM-DD, nhận được: {date_str!r}",
            )
        try:
            today = date.fromisoformat(date_str)
        except ValueError:
            raise HTTPException(
                status_code=400,
                detail=f"Ngày không hợp lệ: {date_str!r}",
            )

    promo_types = classify_day(today)
    promotions = [
        {
            "type": t,
            "description": _PROMOTION_DETAILS[t]["description"],
            "details": _PROMOTION_DETAILS[t]["details"],
        }
        for t in promo_types
    ]
    return {
        "date": today.isoformat(),
        "promotions": promotions,
        "total_promotions": len(promotions),
    }
