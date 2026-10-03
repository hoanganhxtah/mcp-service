import logging
from pathlib import Path
import sys
import uvicorn

# Đảm bảo đường dẫn service root và thư mục app có trong sys.path
SERVICE_ROOT = Path(__file__).resolve().parent
if str(SERVICE_ROOT) not in sys.path:
    sys.path.insert(0, str(SERVICE_ROOT))
if str(SERVICE_ROOT / "app") not in sys.path:
    sys.path.insert(0, str(SERVICE_ROOT / "app"))

from app.core.config import MCP_HOST, MCP_PORT, MCP_LOG_LEVEL

if __name__ == "__main__":
    logging.basicConfig(
        level=getattr(logging, MCP_LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s [%(levelname)s] [MCP] %(name)s: %(message)s",
    )
    _log = logging.getLogger(__name__)
    _log.info("Starting Banking MCP Service on %s:%d ...", MCP_HOST, MCP_PORT)
    uvicorn.run(
        "app.main:app",
        host=MCP_HOST,
        port=MCP_PORT,
        reload=True,
        reload_dirs=[str(SERVICE_ROOT / "app")],
        env_file=".env",
    )
