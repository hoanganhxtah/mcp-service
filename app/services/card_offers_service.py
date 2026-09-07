from fastapi import HTTPException

VALID_CARD_TYPES: frozenset[str] = frozenset(
    {"standard", "gold", "platinum", "VNBank_stepup"}
)

# Mock data — tier differentiation: platinum(5) >= gold(3) >= standard(2)
CARD_DATA: dict[str, dict] = {
    "standard": {
        "card_name": "VNBank Standard Credit Card",
        "offers": [
            {"category": "cashback",  "description": "Hoàn tiền 0.5% cho tất cả giao dịch"},
            {"category": "dining",    "description": "Giảm 10% tại hơn 200 nhà hàng đối tác"},
        ],
        "valid_until": "2026-12-31",
    },
    "gold": {
        "card_name": "VNBank Gold Credit Card",
        "offers": [
            {"category": "cashback",  "description": "Hoàn tiền 1% cho tất cả giao dịch, tối đa 500k/tháng"},
            {"category": "dining",    "description": "Giảm 15% tại hơn 500 nhà hàng đối tác"},
            {"category": "travel",    "description": "Miễn phí bảo hiểm du lịch quốc tế đến 500 triệu VNĐ"},
        ],
        "valid_until": "2026-12-31",
    },
    "platinum": {
        "card_name": "VNBank Platinum Credit Card",
        "offers": [
            {"category": "cashback",   "description": "Hoàn tiền 1.5% không giới hạn mức hoàn"},
            {"category": "dining",     "description": "Giảm 20% tại nhà hàng và chuỗi cao cấp đối tác"},
            {"category": "travel",     "description": "Bảo hiểm du lịch toàn cầu đến 2 tỷ VNĐ + hành lý"},
            {"category": "lounge",     "description": "Phòng chờ sân bay Priority Pass không giới hạn lượt"},
            {"category": "insurance",  "description": "Bảo hiểm tai nạn toàn diện lên đến 2 tỷ VNĐ"},
        ],
        "valid_until": "2026-12-31",
    },
    "VNBank_stepup": {
        "card_name": "VNBank StepUp Mastercard",
        "offers": [
            {"category": "cashback",   "description": "Hoàn tiền 2% mọi giao dịch online"},
            {"category": "stepup",     "description": "Tích điểm nâng hạng thẻ sau 12 tháng (≥5 triệu/tháng)"},
            {"category": "fuel",       "description": "Giảm 5% đổ xăng tại Petrolimex, Shell, BP"},
            {"category": "education",  "description": "Ưu đãi 10% học phí tại 50+ trung tâm đối tác"},
        ],
        "valid_until": "2026-12-31",
    },
}


def get_card_offers_service(card_type: str) -> dict:
    """Trả về ưu đãi thẻ tín dụng theo loại thẻ."""
    if card_type not in VALID_CARD_TYPES:
        raise HTTPException(
            status_code=400,
            detail=(
                f"card_type {card_type!r} không hợp lệ. "
                "Giá trị hợp lệ: standard, gold, platinum, VNBank_stepup"
            ),
        )
    data = CARD_DATA[card_type]
    return {
        "card_type": card_type,
        "card_name": data["card_name"],
        "offers": data["offers"],
        "valid_until": data["valid_until"],
    }
