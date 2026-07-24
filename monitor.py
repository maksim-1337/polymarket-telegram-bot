import logging

from polymarket import polymarket
from database import database

logger = logging.getLogger(__name__)


async def check_whales(bot):
    """
    Проверяет последние сделки Polymarket
    и отправляет уведомления пользователям.
    """

    logger.info("🔍 Проверяем новые сделки...")

    try:
        trades = await polymarket.get_recent_trades(limit=50)

        logger.info("Получено %d сделок от API", len(trades))

        for trade in trades:

            tx = trade["transactionHash"]

            if await database.trade_exists(tx):
                continue

            volume = float(trade["size"]) * float(trade["price"])

            logger.info(
                "Trade | %s | %s | Volume=$%.2f",
                trade["side"],
                trade["title"],
                volume,
            )

            message = (
                "🐋 <b>Whale Alert</b>\n\n"
                f"📈 <b>{trade['title']}</b>\n\n"
                f"📊 Side: {trade['side']}\n"
                f"🎯 Outcome: {trade['outcome']}\n"
                f"💲 Price: ${trade['price']:.4f}\n"
                f"📦 Size: {trade['size']}\n"
                f"💰 Volume: ${volume:,.2f}\n\n"
                f"👤 {trade['proxyWallet'][:8]}..."
            )

            users = await database.get_all_users()

            for telegram_id, premium in users:

                min_volume = 100 if premium else 1000

                if volume < min_volume:
                    continue

                try:
                    await bot.send_message(
                        chat_id=telegram_id,
                        text=message,
                        parse_mode="HTML",
                    )

                    logger.info(
                        "✅ Отправлено пользователю %s",
                        telegram_id,
                    )

                except Exception as e:
                    logger.warning(
                        "Не удалось отправить %s: %s",
                        telegram_id,
                        e,
                    )

            await database.save_trade(tx)

            await database.save_trade_history(trade)

    except Exception:
        logger.exception("Ошибка мониторинга Polymarket")
