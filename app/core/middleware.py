import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request

logger = logging.getLogger("banking-mcp")


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        logger.info("📥 %s %s", request.method, request.url)
        response = await call_next(request)
        elapsed = (time.time() - start) * 1000
        logger.info("📤 status=%d took=%.1fms", response.status_code, elapsed)
        return response
