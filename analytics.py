from database import database


async def get_stats():
    users = await database.get_all_users()

    total_users = len(users)
    premium_users = sum(1 for _, premium in users if premium)

    return {
        "users": total_users,
        "premium": premium_users,
        "free": total_users - premium_users,
    }
