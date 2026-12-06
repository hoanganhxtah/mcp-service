from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class IssueReportRequest(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True, extra="forbid"
        )

    content: str = Field(
        min_length=1, max_length=10000, description="Nội dung yêu cầu hỗ trợ của người dùng"
    )
    emails: list[str] | None = Field(
        default=None, min_length=1, max_length=20, description="Địa chỉ trong danh sách cấu hình; bỏ trống để gửi tất cả"
    )


class IssueReportResponse(BaseModel):
    status: Literal["sent", "partial", "failed", "delivery_unknown"]
    message: str
