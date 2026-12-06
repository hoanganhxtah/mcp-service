import os
from dotenv import load_dotenv

load_dotenv()

# Server
MCP_HOST: str = os.getenv("MCP_HOST", "0.0.0.0")
MCP_PORT: int = int(os.getenv("MCP_PORT", "8003"))
MCP_LOG_LEVEL: str = os.getenv("MCP_LOG_LEVEL", "INFO")
CONTEXT_PATH: str = os.getenv("MCP_CONTEXT_PATH", "/api/v1")

# Gmail can both send and receive support requests. SMTP variables remain optional overrides.
GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS", "").strip()
GMAIL_APP_PASSWORD = "".join(os.getenv("GMAIL_APP_PASSWORD", "").split())
SMTP_HOST = os.getenv("SMTP_HOST") or "smtp.gmail.com"
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_SECURITY = os.getenv("SMTP_SECURITY", "starttls")
SMTP_USERNAME = os.getenv("SMTP_USERNAME") or GMAIL_ADDRESS
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD") or GMAIL_APP_PASSWORD
SMTP_FROM = os.getenv("SMTP_FROM") or GMAIL_ADDRESS
REPORT_TO_EMAILS = os.getenv("REPORT_TO_EMAILS") or GMAIL_ADDRESS
SMTP_TIMEOUT_SECONDS = float(os.getenv("SMTP_TIMEOUT_SECONDS", "15"))

WEATHER_API_URL = os.getenv("WEATHER_API_URL", "https://api.open-meteo.com/v1/forecast")
WEATHER_GEOCODING_URL = os.getenv(
    "WEATHER_GEOCODING_URL", "https://geocoding-api.open-meteo.com/v1/search"
)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
WEATHER_TIMEOUT_SECONDS = float(os.getenv("WEATHER_TIMEOUT_SECONDS", "15"))
