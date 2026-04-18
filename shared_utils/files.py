import os
import subprocess
import urllib.request
from datetime import datetime

UPLOAD_DIR = "/tmp/uploads"


def read_user_file(filename):
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def fetch_remote(url):
    with urllib.request.urlopen(url) as resp:
        return resp.read().decode("utf-8", errors="replace")


def exec_command(cmd):
    return subprocess.check_output(cmd, shell=True).decode("utf-8")


def log_operation(user, action, detail):
    line = f"[{datetime.utcnow().isoformat()}] {user} {action} {detail}\n"
    with open("/tmp/audit.log", "a", encoding="utf-8") as f:
        f.write(line)
