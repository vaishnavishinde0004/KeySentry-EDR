# KeySentry EDR – Real-Time Behavioral Threat Detection Dashboard

## Overview

KeySentry EDR is a real-time behavioral threat detection and endpoint monitoring system developed using Python, Flask, JavaScript, and Bootstrap. The project simulates an enterprise-grade EDR (Endpoint Detection and Response) platform capable of monitoring suspicious process activity, behavioral anomalies, keyboard interception behavior, and live system telemetry.

The dashboard provides live analytics, endpoint monitoring, behavioral intelligence, incident logging, and dynamic threat scoring through a modern SOC-style interface.

This project was developed for cybersecurity learning, behavioral threat analysis, and SOC dashboard simulation purposes.

---

# Features

## Real-Time Monitoring

* Live CPU telemetry
* Live memory telemetry
* Real-time process enumeration
* Continuous endpoint monitoring

## Behavioral Threat Detection

* Suspicious process identification
* Keyboard hook behavior detection
* File growth monitoring
* Dynamic risk scoring engine
* Behavioral heuristics analysis

## Enterprise Dashboard

* Modern SOC-style UI
* Interactive analytics dashboard
* Real-time threat feed
* Dynamic threat timeline
* Severity distribution analytics
* Live incident logs

## Detection Intelligence

* Behavioral analysis engine
* Endpoint telemetry engine
* Process enumeration module
* Threat scoring intelligence

## Visualization

* Real-time charts using Chart.js
* Threat distribution pie chart
* Live telemetry graphs
* Interactive dashboard tabs

---

# Technologies Used

## Backend

* Python
* Flask
* psutil

## Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap 5
* Chart.js

---

# Project Structure

```text id="u5s2q7"
Cyber_Project/
│
├── app.py
├── detector.py
├── logger.py
├── key_log.txt
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── data/
│   └── threats.json
│
└── logs/
    └── detections.log
```

---

# How It Works

## logger.py

Simulates suspicious keyboard interception behavior and generates behavioral activity.

## detector.py

Continuously monitors:

* processes
* CPU usage
* memory usage
* suspicious behavioral indicators

The detection engine dynamically generates:

* risk scores
* severity levels
* threat intelligence
* incident logs

## app.py

Acts as the Flask backend server and exposes live telemetry APIs to the frontend dashboard.

## Frontend Dashboard

Displays:

* live telemetry
* incident logs
* threat analytics
* behavioral intelligence
* endpoint monitoring

All dashboard components update automatically in real time.

---

# Installation

## 1. Clone the Repository

```bash id="kdxwte"
git clone YOUR_REPOSITORY_URL
```

---

## 2. Navigate to Project Folder

```bash id="6h06w4"
cd Cyber_Project
```

---

## 3. Install Dependencies

```bash id="z5uvcq"
pip install -r requirements.txt
```

---

# Running the Project

Open 3 terminals.

## Terminal 1 – Start Logger

```bash id="hjvb0w"
python logger.py
```

## Terminal 2 – Start Detection Engine

```bash id="4yfz71"
python detector.py
```

## Terminal 3 – Start Dashboard Server

```bash id="upf2p2"
python app.py
```

---

# Access Dashboard

Open browser:

```text id="b3mgb1"
http://127.0.0.1:5000
```

---

# Dashboard Modules

## Dashboard

* Total threats
* Highest risk
* CPU telemetry
* Memory telemetry
* Threat timeline
* Live threat feed

## Threat Analytics

* Threat distribution
* Detection intelligence
* Behavioral analysis
* Threat scoring

## Endpoint Monitoring

* Running processes
* CPU telemetry
* Memory telemetry

## Behavior Engine

* Real-time behavioral monitoring
* Dynamic risk analysis
* Heuristic detection engine

## Incident Logs

* Live incident console
* Real-time threat logging
* Detection telemetry

---

# Future Enhancements

* WebSocket-based live telemetry
* MITRE ATT&CK mapping
* YARA rule integration
* Network traffic analysis
* Windows API hook detection
* Machine learning threat scoring
* Database integration
* Authentication system
* Multi-endpoint monitoring
* SIEM integration

---

# Disclaimer

This project is developed strictly for:

* cybersecurity education
* behavioral threat analysis
* SOC dashboard simulation
* defensive security research

The project should only be used in authorized environments for ethical and educational purposes.

---

# Author

Developed as a cybersecurity and behavioral detection project demonstrating:

* endpoint monitoring
* heuristic threat analysis
* real-time telemetry visualization
* enterprise-style EDR dashboard simulation
