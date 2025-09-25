from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os
LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "app.log")
app = Flask(__name__)
CORS(app)

@app.route("/logs/recent", methods=["GET"])
def recent():
    if not os.path.exists(LOG_FILE):
        return jsonify({"logs":[]})
    with open(LOG_FILE,"r") as f:
        lines = f.readlines()[-200:]
    return jsonify({"logs": [l.strip() for l in lines]})

@app.route("/health")
def health():
    return jsonify({"status":"ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
