
from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

attempts = 0
alerts = 0
logs = []

@app.route("/")
def home():
    return "Security Monitoring System Running Successfully!"

@app.route("/dashboard", methods=["GET"])
def dashboard():
    return jsonify({
        "status": "ACTIVE",
        "attempts": attempts,
        "alerts": alerts,
        "logs": logs[-10:]
    })

@app.route("/monitor", methods=["POST"])
def monitor():
    global attempts, alerts

    data = request.get_json(silent=True) or {}
    username = str(data.get("username", "Guest")).strip()

    if not username:
        return jsonify({"message": "Enter username"}), 400

    attempts += 1

    if attempts > 3:
        alerts += 1

    time = datetime.now().strftime("%H:%M:%S")

    message = f"{time} - {username} - Activity Recorded"
    logs.append(message)

    print(message, flush=True)

    return jsonify({
        "message": "Monitoring Successful",
        "attempts": attempts,
        "alerts": alerts
    })

if __name__ == "__main__":
    print("================================")
    print(" SECURITY MONITORING SYSTEM")
    print("================================")
    print("System Status : ACTIVE")
    print("Backend       : RUNNING")
    print("================================")

    app.run(host="127.0.0.1", port=5000, debug=False)
