from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()


@dataclass(slots=True)
class Config:
    bot_token: str
    admin_id: int
    polymarket_api: str
    check_interval: int
    whale_volume: float
    database: str


config = Config(
    bot_token=os.getenv("BOT_TOKEN", ""),
    admin_id=int(os.getenv("ADMIN_ID", "0")),
    polymarket_api=os.getenv(
        "POLYMARKET_API",
        "https://data-api.polymarket.com"
    ),
    check_interval=int(
        os.getenv("CHECK_INTERVAL", "15")
    ),
    whale_volume=float(
        os.getenv("WHALE_VOLUME", "50000")
    ),
    database=os.getenv(
        "DATABASE",
        "whales.db"
    ),
)
