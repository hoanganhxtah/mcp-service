from fastapi import APIRouter

from models.report_schema import IssueReportRequest, IssueReportResponse
from services.report_service import submit_issue_report_service

router = APIRouter(tags=["Issue reports"])


@router.post(
    "/issue-reports", operation_id="submit_issue_report", response_model=IssueReportResponse,
    summary="Gửi yêu cầu hỗ trợ của người dùng qua email",
    description=(
        "Dùng khi người dùng muốn gặp tư vấn viên hoặc gửi báo lỗi, phản ánh, góp ý. "
        "Truyền content. emails là danh sách địa chỉ đã cấu hình, bỏ trống để gửi tất cả. "
        "Đọc status/message để thông báo kết quả chính xác cho người dùng."
    ),
)
def submit_issue_report(request: IssueReportRequest):
    return submit_issue_report_service(request)
