import aiosqlite

from config import config


class Database:
    def __init__(self):
        self.db_path = config.database

    async def init(self):
        async with aiosqlite.connect(self.db_path) as db:

            # Пользователи
            await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                username TEXT,
                premium INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)

            # Уже обработанные сделки
            await db.execute("""
            CREATE TABLE IF NOT EXISTS processed_trades (
                trade_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)

            # История всех сделок
            await db.execute("""
            CREATE TABLE IF NOT EXISTS trades_history (
                trade_id TEXT PRIMARY KEY,
                title TEXT,
                side TEXT,
                outcome TEXT,
                price REAL,
                size REAL,
                volume REAL,
                wallet TEXT,
                timestamp INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)

            await db.commit()

    async def add_user(self, telegram_id: int, username: str | None):

        async with aiosqlite.connect(self.db_path) as db:

            await db.execute(
                """
                INSERT OR IGNORE INTO users
                (telegram_id, username)
                VALUES (?, ?)
                """,
                (telegram_id, username),
            )

            await db.commit()

    async def set_premium(self, telegram_id: int):

        async with aiosqlite.connect(self.db_path) as db:

            await db.execute(
                """
                UPDATE users
                SET premium = 1
                WHERE telegram_id = ?
                """,
                (telegram_id,),
            )

            await db.commit()

    async def is_premium(self, telegram_id: int) -> bool:

        async with aiosqlite.connect(self.db_path) as db:

            cursor = await db.execute(
                """
                SELECT premium
                FROM users
                WHERE telegram_id = ?
                """,
                (telegram_id,),
            )

            row = await cursor.fetchone()

            if row is None:
                return False

            return bool(row[0])

    async def get_all_users(self):

        async with aiosqlite.connect(self.db_path) as db:

            cursor = await db.execute(
                """
                SELECT telegram_id, premium
                FROM users
                """
            )

            return await cursor.fetchall()

    async def trade_exists(self, trade_id: str) -> bool:

        async with aiosqlite.connect(self.db_path) as db:

            cursor = await db.execute(
                """
                SELECT trade_id
                FROM processed_trades
                WHERE trade_id = ?
                """,
                (trade_id,),
            )

            return await cursor.fetchone() is not None

    async def save_trade(self, trade_id: str):

        async with aiosqlite.connect(self.db_path) as db:

            await db.execute(
                """
                INSERT OR IGNORE INTO processed_trades
                (trade_id)
                VALUES (?)
                """,
                (trade_id,),
            )

            await db.commit()

    async def save_trade_history(self, trade):

        volume = float(trade["size"]) * float(trade["price"])

        async with aiosqlite.connect(self.db_path) as db:

            await db.execute(
                """
                INSERT OR IGNORE INTO trades_history
                (
                    trade_id,
                    title,
                    side,
                    outcome,
                    price,
                    size,
                    volume,
                    wallet,
                    timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    trade["transactionHash"],
                    trade["title"],
                    trade["side"],
                    trade["outcome"],
                    float(trade["price"]),
                    float(trade["size"]),
                    volume,
                    trade["proxyWallet"],
                    trade["timestamp"],
                ),
            )

            await db.commit()


database = Database()
