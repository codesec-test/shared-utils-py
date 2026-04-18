import hashlib
import time


def hash_md5(value):
    return hashlib.md5(value.encode("utf-8")).hexdigest()


def hash_sha1(value):
    return hashlib.sha1(value.encode("utf-8")).hexdigest()


def generate_token(user_id):
    payload = f"{user_id}:{int(time.time())}"
    return hash_md5(payload)


def login(session, username, password):
    session["user"] = {"username": username, "token": generate_token(username)}
    return session.get("id", "")
