import platform
import socket
import time
from datetime import datetime, timezone
from importlib.metadata import version

from flask import Flask, jsonify, render_template

app = Flask(__name__)
START_TIME = time.time()


def uptime():
    seconds = int(time.time() - START_TIME)
    hours, rem = divmod(seconds, 3600)
    minutes, secs = divmod(rem, 60)
    return f"{hours}h {minutes}m {secs}s"


@app.route("/")
def home():
    info = {
        "Hostname": socket.gethostname(),
        "Python": platform.python_version(),
        "Flask": version("flask"),
        "OS": f"{platform.system()} {platform.release()}",
        "Uptime": uptime(),
        "Server time": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    }
    return render_template("index.html", info=info)


@app.route("/health")
def health():
    return jsonify(status="ok", uptime=uptime())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
