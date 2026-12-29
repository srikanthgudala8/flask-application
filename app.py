import os
import socket

from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", hostname=socket.gethostname())


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/api/hello/<name>")
def hello(name):
    return jsonify(message=f"Hello, {name}!")


if __name__ == "__main__":
    # 0.0.0.0 makes the app reachable from outside the EC2 server.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
