from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton(
                "🐋 Whale Alerts",
                callback_data="alerts",
            )
        ],
        [
            InlineKeyboardButton(
                "⚙️ Настройки",
                callback_data="settings",
            )
        ],
        [
            InlineKeyboardButton(
                "⭐ Premium",
                callback_data="premium",
            )
        ],
        [
            InlineKeyboardButton(
                "👤 Профиль",
                callback_data="profile",
            )
        ],
        [
            InlineKeyboardButton(
                "ℹ️ Помощь",
                callback_data="help",
            )
        ],
    ]

    return InlineKeyboardMarkup(keyboard)
