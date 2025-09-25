from flask import Flask, jsonify, request
import os, json, time
DATA_DIR = "/app/data"
PACKETS_FILE = os.path.join(DATA_DIR, "packets.json")

app = Flask(__name__)

def load_packets():
    pkts=[]
    if os.path.exists(PACKETS_FILE):
        with open(PACKETS_FILE,"r") as f:
            for line in f:
                try:
                    pkts.append(json.loads(line))
                except:
                    pass
    return pkts

@app.route("/stats", methods=["GET"])
def stats():
    pkts = load_packets()
    total = len(pkts)
    proto_counts = {}
    top_src = {}
    for p in pkts:
        proto_counts[p.get("proto","UNKNOWN")] = proto_counts.get(p.get("proto","UNKNOWN"),0)+1
        top_src[p.get("src")] = top_src.get(p.get("src"),0)+1
    top_src_list = sorted(top_src.items(), key=lambda x:-x[1])[:5]
    return jsonify({
        "total_packets": total,
        "protocols": proto_counts,
        "top_src": top_src_list
    })

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json or {}
    # trivial analysis example: flag large packets
    pkts = load_packets()
    large = [p for p in pkts if p.get("len",0) > int(data.get("threshold",1500))]
    return jsonify({"large_count": len(large), "sample": large[:5]})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status":"ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
