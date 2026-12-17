import os
import platform
import socket
import time
from datetime import datetime, timezone
from importlib.metadata import version

from flask import Flask, jsonify, render_template

app = Flask(__name__)
START_TIME = time.time()


def uptime_seconds():
    return int(time.time() - START_TIME)


@app.route("/")
def home():
    details = {
        "Hostname": socket.gethostname(),
        "Runtime": "Docker container" if os.path.exists("/.dockerenv") else "Host process",
        "Python": platform.python_version(),
        "Flask": version("flask"),
        "OS": f"{platform.system()} {platform.release()}",
        "Started": datetime.fromtimestamp(START_TIME, timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }
    return render_template("index.html", details=details, uptime=uptime_seconds())


@app.route("/health")
def health():
    return jsonify(status="ok", uptime_seconds=uptime_seconds())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
