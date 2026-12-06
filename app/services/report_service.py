"""Send user requests to configured support email addresses."""
import logging
import re
import smtplib
import ssl
from email.message import EmailMessage
from fastapi import HTTPException
from core import config
from models.report_schema import IssueReportRequest, IssueReportResponse

logger = logging.getLogger("report-service")
EMAIL_PATTERN = r"[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+"


def submit_issue_report_service(request: IssueReportRequest) -> IssueReportResponse:
    configured = [email.strip() for email in config.REPORT_TO_EMAILS.split(",") if email.strip()]
    recipients = request.emails or configured
    if (not config.SMTP_HOST or not config.SMTP_USERNAME or not config.SMTP_PASSWORD
            or not re.fullmatch(EMAIL_PATTERN, config.SMTP_FROM)
            or not configured or any(not re.fullmatch(EMAIL_PATTERN, email) for email in configured)
            or config.SMTP_SECURITY not in {"starttls", "ssl", "plain"}):
        raise HTTPException(503, "Cần cấu hình Gmail và mật khẩu ứng dụng hoặc thông tin SMTP hợp lệ.")
    allowed = {email.casefold() for email in configured}
    if any(email.casefold() not in allowed for email in recipients):
        raise HTTPException(400, "Địa chỉ nhận phải thuộc danh sách cấu hình trên server.")

    message = EmailMessage()
    message["Subject"] = "Yêu cầu hỗ trợ từ người dùng"
    message["From"] = config.SMTP_FROM
    message["To"] = ", ".join(recipients)
    message.set_content(request.content)
    client = None
    submitting = False
    authenticating = False
    try:
        options = {"timeout": config.SMTP_TIMEOUT_SECONDS}
        if config.SMTP_SECURITY == "ssl":
            client = smtplib.SMTP_SSL(config.SMTP_HOST, config.SMTP_PORT, context=ssl.create_default_context(), **options)
        else:
            client = smtplib.SMTP(config.SMTP_HOST, config.SMTP_PORT, **options)
        if config.SMTP_SECURITY == "starttls":
            client.starttls(context=ssl.create_default_context())
        if config.SMTP_USERNAME:
            authenticating = True
            client.login(config.SMTP_USERNAME, config.SMTP_PASSWORD)
            authenticating = False
        submitting = True
        refused = client.send_message(message, from_addr=config.SMTP_FROM, to_addrs=recipients)
        if refused:
            return IssueReportResponse(status="partial", message="Một số địa chỉ không nhận được email.")
        return IssueReportResponse(status="sent", message="Máy chủ email đã tiếp nhận yêu cầu hỗ trợ.")
    except smtplib.SMTPAuthenticationError as exc:
        logger.warning("SMTP authentication rejected with code %s", exc.smtp_code)
        return IssueReportResponse(status="failed", message="Gmail từ chối xác thực. Kiểm tra địa chỉ Gmail và mật khẩu ứng dụng.")
    except smtplib.SMTPResponseException as exc:
        logger.warning("SMTP rejected support request with code %s", exc.smtp_code)
        return IssueReportResponse(status="failed", message="Không gửi được yêu cầu hỗ trợ.")
    except (smtplib.SMTPException, OSError) as exc:
        logger.warning("SMTP transport failed: type=%s, authenticating=%s, submitting=%s", type(exc).__name__, authenticating, submitting)
        if submitting:
            return IssueReportResponse(status="delivery_unknown", message="Chưa xác định được email đã gửi thành công hay chưa.")
        if authenticating:
            return IssueReportResponse(status="failed", message="Kết nối Gmail bị đóng khi xác thực. Kiểm tra mật khẩu ứng dụng và trạng thái tài khoản Google.")
        return IssueReportResponse(status="failed", message="Không kết nối được máy chủ email.")
    finally:
        if client is not None:
            client.close()
