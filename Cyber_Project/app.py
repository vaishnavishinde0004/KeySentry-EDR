from flask import Flask, render_template, jsonify
import psutil
import json
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

THREAT_FILE = os.path.join(BASE_DIR, "data", "threats.json")
LOG_FILE = os.path.join(BASE_DIR, "logs", "detections.log")


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/api/dashboard')
def dashboard():

    threats = []

    if os.path.exists(THREAT_FILE):

        with open(THREAT_FILE, "r") as f:

            try:
                threats = json.load(f)

            except:
                threats = []

    # REAL CPU TELEMETRY
    cpu = psutil.cpu_percent(interval=0.5)

    # REAL MEMORY TELEMETRY
    memory = psutil.virtual_memory().percent

    processes = []

    for proc in psutil.process_iter([
        'pid',
        'name',
        'cpu_percent',
        'memory_percent'
    ]):

        try:

            processes.append({

                "pid": proc.info['pid'],

                "name": proc.info['name'],

                "cpu": proc.info['cpu_percent'],

                "memory": round(
                    proc.info['memory_percent'],
                    2
                )
            })

        except:
            pass

    process_count = len(processes)

    highest_risk = 0

    severity_distribution = {

        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0,
        "CRITICAL": 0
    }

    for threat in threats:

        severity_distribution[
            threat['severity']
        ] += 1

        if threat["risk_score"] > highest_risk:

            highest_risk = threat["risk_score"]

    logs = []

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, "r") as f:

            logs = f.readlines()[-40:]

    return jsonify({

        "time": datetime.now().strftime(
            "%H:%M:%S"
        ),

        "cpu": cpu,

        "memory": memory,

        "process_count": process_count,

        "highest_risk": highest_risk,

        "threat_count": len(threats),

        "threats": threats[-15:],

        "logs": logs,

        "processes": processes[:15],

        "severity_distribution":
        severity_distribution
    })


if __name__ == "__main__":

    app.run(debug=True)