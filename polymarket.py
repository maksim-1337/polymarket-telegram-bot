import httpx

from config import config


class PolymarketClient:
    def __init__(self):
        self.base_url = config.polymarket_api

    async def get_recent_trades(self, limit: int = 50):
        url = f"{self.base_url}/trades"

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(
                url,
                params={"limit": limit},
            )

            response.raise_for_status()

            return response.json()


polymarket = PolymarketClient()
