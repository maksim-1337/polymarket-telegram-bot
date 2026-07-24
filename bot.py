import logging

from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    PreCheckoutQueryHandler,
    filters,
)

from config import config
from database import database
from handlers import start, buttons, stats
from monitor import check_whales
from payments import (
    pre_checkout,
    successful_payment,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


async def whale_job(context: ContextTypes.DEFAULT_TYPE):
    await check_whales(context.bot)


async def post_init(app: Application):
    await database.init()

    app.job_queue.run_repeating(
        whale_job,
        interval=config.check_interval,
        first=5,
        name="whale_monitor",
    )


def main():
    app = (
        Application.builder()
        .token(config.bot_token)
        .post_init(post_init)
        .build()
    )

    # Команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stats", stats))

    # Кнопки
    app.add_handler(CallbackQueryHandler(buttons))

    # Telegram Stars
    app.add_handler(PreCheckoutQueryHandler(pre_checkout))
    app.add_handler(
        MessageHandler(
            filters.SUCCESSFUL_PAYMENT,
            successful_payment,
        )
    )

    logging.info("✅ Bot started")

    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
