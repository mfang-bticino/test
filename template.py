def format_activity_summary(user):
    return (
        f"{user['name']}: "
        f"{user['logins']} logins, "
        f"{user['uploads']} uploads, "
        f"last seen on {user['last_seen']}"
    )
