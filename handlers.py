from analytics import get_stats
from telegram import Update
from telegram.ext import ContextTypes

from database import database
from keyboards import main_menu
from payments import buy_premium


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    await database.add_user(
        telegram_id=user.id,
        username=user.username,
    )

    premium = await database.is_premium(user.id)

    status = "⭐ Premium" if premium else "🆓 Free"

    await update.message.reply_text(
        text=(
            "🐋 <b>Polymarket Whale Bot</b>\n\n"
            f"👋 Привет, <b>{user.first_name}</b>!\n\n"
            f"👤 Username: @{user.username if user.username else 'не указан'}\n"
            f"⭐ Статус: {status}\n\n"
            "Выберите действие ниже 👇"
        ),
        parse_mode="HTML",
        reply_markup=main_menu(),
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    if query.data == "alerts":

        await query.edit_message_text(
            "🐋 <b>Whale Alerts</b>\n\n"
            "Здесь будут отображаться последние крупные сделки Polymarket.",
            parse_mode="HTML",
            reply_markup=main_menu(),
        )

    elif query.data == "premium":

        if await database.is_premium(query.from_user.id):

            await query.edit_message_text(
                "⭐ <b>Premium уже активирован</b>\n\n"
                "Спасибо за поддержку проекта ❤️",
                parse_mode="HTML",
                reply_markup=main_menu(),
            )

        else:

            await buy_premium(update, context)

    elif query.data == "profile":

        premium = await database.is_premium(query.from_user.id)

        status = "⭐ Premium" if premium else "🆓 Free"

        user = query.from_user

        await query.edit_message_text(
            text=(
                "👤 <b>Ваш профиль</b>\n\n"
                f"🆔 ID: <code>{user.id}</code>\n"
                f"👤 Username: @{user.username if user.username else 'не указан'}\n"
                f"⭐ Статус: {status}\n\n"
                "Спасибо, что пользуетесь ботом!"
            ),
            parse_mode="HTML",
            reply_markup=main_menu(),
        )

    elif query.data == "settings":

        await query.edit_message_text(
            text=(
                "⚙️ <b>Настройки</b>\n\n"
                "🚧 Этот раздел находится в разработке.\n\n"
                "Совсем скоро здесь можно будет:\n"
                "• менять минимальный объём сделки\n"
                "• выбирать рынки\n"
                "• включать и выключать уведомления"
            ),
            parse_mode="HTML",
            reply_markup=main_menu(),
        )

    elif query.data == "help":

        await query.edit_message_text(
            text=(
                "ℹ️ <b>Помощь</b>\n\n"
                "🐋 Бот отслеживает крупные сделки на Polymarket.\n\n"
                "⭐ Premium открывает расширенные возможности."
            ),
            parse_mode="HTML",
            reply_markup=main_menu(),
        )
async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):

    data = await get_stats()

    await update.message.reply_text(
        (
            "📊 <b>Статистика бота</b>\n\n"
            f"👥 Пользователей: <b>{data['users']}</b>\n"
            f"⭐ Premium: <b>{data['premium']}</b>\n"
            f"🆓 Free: <b>{data['free']}</b>"
        ),
        parse_mode="HTML",
    )
