import psutil
import os
import json
import time
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LOG_FILE = os.path.join(BASE_DIR, "key_log.txt")
THREAT_FILE = os.path.join(BASE_DIR, "data", "threats.json")
DETECTION_LOG = os.path.join(BASE_DIR, "logs", "detections.log")

suspicious_keywords = [
    "pynput",
    "keyboard",
    "listener",
    "keylogger"
]

previous_log_size = 0
existing_threats = set()


def calculate_risk(growth, cpu, memory):

    score = 0

    if growth > 50:
        score += 30

    if growth > 150:
        score += 30

    if cpu > 10:
        score += 20

    if memory > 5:
        score += 20

    return min(score, 100)


def get_severity(score):

    if score < 30:
        return "LOW"

    elif score < 60:
        return "MEDIUM"

    elif score < 85:
        return "HIGH"

    else:
        return "CRITICAL"


def write_detection_log(threat):

    with open(DETECTION_LOG, "a", encoding="utf-8") as f:

        f.write("\n")
        f.write("=" * 70 + "\n")
        f.write(f"[{threat['time']}] THREAT DETECTED\n")
        f.write("=" * 70 + "\n")
        f.write(f"Process      : {threat['process']}\n")
        f.write(f"PID          : {threat['pid']}\n")
        f.write(f"Command      : {threat['command']}\n")
        f.write(f"CPU Usage    : {threat['cpu']}%\n")
        f.write(f"Memory Usage : {threat['memory']}%\n")
        f.write(f"Risk Score   : {threat['risk_score']}/100\n")
        f.write(f"Severity     : {threat['severity']}\n")
        f.write(f"Keystrokes   : {threat['keystrokes']}\n")
        f.write("=" * 70 + "\n")


while True:

    threats = []

    current_log_size = 0

    if os.path.exists(LOG_FILE):
        current_log_size = os.path.getsize(LOG_FILE)

    keystroke_growth = current_log_size - previous_log_size

    previous_log_size = current_log_size

    for proc in psutil.process_iter([
        'pid',
        'name',
        'cmdline',
        'cpu_percent',
        'memory_percent'
    ]):

        try:

            cmdline = proc.info.get('cmdline')

            if cmdline:

                cmd_str = " ".join(cmdline).lower()

                suspicious = any(
                    keyword in cmd_str
                    for keyword in suspicious_keywords
                )

                if suspicious:

                    cpu = proc.info['cpu_percent']
                    memory = round(proc.info['memory_percent'], 2)

                    risk_score = calculate_risk(
                        keystroke_growth,
                        cpu,
                        memory
                    )

                    severity = get_severity(risk_score)

                    unique_id = f"{proc.info['pid']}_{risk_score}"

                    if unique_id not in existing_threats:

                        existing_threats.add(unique_id)

                        threat = {

                            "time": datetime.now().strftime("%H:%M:%S"),

                            "process": proc.info['name'],

                            "pid": proc.info['pid'],

                            "command": cmd_str,

                            "cpu": cpu,

                            "memory": memory,

                            "risk_score": risk_score,

                            "severity": severity,

                            "keystrokes": keystroke_growth
                        }

                        threats.append(threat)

                        write_detection_log(threat)

        except:
            continue

    with open(THREAT_FILE, "w", encoding="utf-8") as f:
        json.dump(threats, f, indent=4)

    time.sleep(2)