from flask import Flask, jsonify, request
import threading, time, os, json
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)
PACKETS_FILE = os.path.join(DATA_DIR, "packets.json")

app = Flask(__name__)
capture_thread = None
stop_flag = threading.Event()

def simulate_capture():
    i = 1
    while not stop_flag.is_set():
        pkt = {
            "id": i,
            "src": f"192.168.1.{(i%254)+1}",
            "dst": f"10.0.0.{(i%254)+1}",
            "proto": "TCP" if i%2==0 else "UDP",
            "len": 60 + (i%100),
            "ts": time.time()
        }
        # append to file
        try:
            with open(PACKETS_FILE, "a") as f:
                f.write(json.dumps(pkt) + "\n")
        except Exception as e:
            print("Write error", e)
        i += 1
        time.sleep(0.5)

@app.route("/start", methods=["POST"])
def start():
    global capture_thread, stop_flag
    if capture_thread and capture_thread.is_alive():
        return jsonify({"status":"running"}), 200
    stop_flag.clear()
    capture_thread = threading.Thread(target=simulate_capture, daemon=True)
    capture_thread.start()
    return jsonify({"status":"started"}), 200

@app.route("/stop", methods=["POST"])
def stop():
    global stop_flag
    stop_flag.set()
    return jsonify({"status":"stopping"}), 200

@app.route("/packets", methods=["GET"])
def packets():
    # return last N packets
    n = int(request.args.get("n", "50"))
    out = []
    if os.path.exists(PACKETS_FILE):
        with open(PACKETS_FILE, "r") as f:
            for line in f:
                try:
                    out.append(json.loads(line))
                except:
                    pass
    return jsonify(out[-n:])

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status":"ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
