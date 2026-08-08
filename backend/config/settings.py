import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(
    Path(__file__).resolve().parent.parent / ".env"
)

REDFISH_HOST = os.getenv(
    "REDFISH_HOST",
    "http://localhost:8000",
)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://localhost:5432/aiops",
)

USERNAME = os.getenv(
    "REDFISH_USERNAME",
    "username",
)

PASSWORD = os.getenv(
    "REDFISH_PASSWORD",
    "password",
)
