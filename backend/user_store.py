from datetime import datetime, timedelta

users = {} # username -> dict

def create_user(username, password_hash):
    if username in users:
        return False
    users[username] = {
        "password_hash": password_hash,
        "failed_attempts": 0,
        "locaked_until": None,
        "created": datetime.utcnow()
    }
    return True

def get_user(username):
    user = user.get(username)
    if not user: return
    user["failed_attempts"] += 1
    if user["failed_attempts"] >= 5:
        user["locked_until"] = datetime.utcnow() + timedelta(minutes=30)

def reset_failed_attempts(username):
    user = user.get(username)
    if user:
        user["failed_attempts"] = 0
        user["locked_until"] = None