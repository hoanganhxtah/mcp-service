import sys
import os

# Đảm bảo import relative hoạt động khi chạy từ thư mục gốc workspace
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

from core.config import MCP_HOST, MCP_PORT, MCP_LOG_LEVEL, CONTEXT_PATH
from core.logger import setup_logger
from core.middleware import LoggingMiddleware
from controllers.datetime_controller import router as datetime_router
from controllers.promotions_controller import router as promotions_router
from controllers.card_offers_controller import router as card_offers_router
from controllers.report_controller import router as report_router
from controllers.weather_controller import router as weather_router

logger = setup_logger("banking-mcp")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Banking MCP Service ready | port=%d", MCP_PORT)
    yield
    logger.info("🛑 Banking MCP Service shutting down")


app = FastAPI(
    title="Banking MCP Service",
    description=(
        "MCP server cung cấp banking tools: ngày giờ Việt Nam, ưu đãi theo ngày đặc biệt, "
        "ưu đãi thẻ tín dụng VNBank, gửi báo cáo vấn đề qua email và dự báo thời tiết. "
        "Được mount tự động thành MCP tools qua FastApiMCP."
    ),
    version="1.0.0",
    docs_url=f"{CONTEXT_PATH}/docs",
    redoc_url=f"{CONTEXT_PATH}/redoc",
    openapi_url=f"{CONTEXT_PATH}/openapi.json",
    lifespan=lifespan,
)

app.add_middleware(LoggingMiddleware)

# ── Mount routers ─────────────────────────────────────────────────────────────
app.include_router(datetime_router, prefix=CONTEXT_PATH)
app.include_router(promotions_router, prefix=CONTEXT_PATH)
app.include_router(card_offers_router, prefix=CONTEXT_PATH)
app.include_router(report_router, prefix=CONTEXT_PATH)
app.include_router(weather_router, prefix=CONTEXT_PATH)


# ── Health ────────────────────────────────────────────────────────────────────
@app.get("/health", tags=["Health"])
async def health():
    return {"status": "healthy", "service": "banking-mcp"}


# ── MCP — dùng HTTP transport (streamable-http, recommended) ─────────────────
mcp = FastApiMCP(app, name="Banking MCP Service")
mcp.mount_http()


if __name__ == "__main__":
    import uvicorn

    logging.basicConfig(
        level=getattr(logging, MCP_LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s [%(levelname)s] [MCP] %(name)s: %(message)s",
    )
    uvicorn.run(
        "main:app",
        host=MCP_HOST,
        port=MCP_PORT,
        reload=True,
    )
