import os
from dotenv import load_dotenv

load_dotenv()

# Server
MCP_HOST: str = os.getenv("MCP_HOST", "0.0.0.0")
MCP_PORT: int = int(os.getenv("MCP_PORT", "8001"))
MCP_LOG_LEVEL: str = os.getenv("MCP_LOG_LEVEL", "INFO")
CONTEXT_PATH: str = os.getenv("MCP_CONTEXT_PATH", "/api/v1")
