import time, os, random
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "app.log")
levels = ["INFO","WARN","ERROR","DEBUG"]
messages = [
    "User login succeeded",
    "Connection timeout to 10.0.0.5",
    "Packet parsing failed for id=123",
    "Disk usage at 78%",
    "Service restarted"
]

def append_log():
    with open(LOG_FILE,"a") as f:
        while True:
            line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {random.choice(levels)} {random.choice(messages)}\n"
            f.write(line)
            f.flush()
            time.sleep(1.2)

if __name__ == '__main__':
    append_log()
