# 🛡️ SentinelX

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Version](https://img.shields.io/badge/Version-1.0.0-orange)

## Overview

SentinelX is a lightweight SIEM and intrusion detection
prototype designed for defensive cybersecurity, security
event analysis, and threat detection.

## Dashboard

![SentinelX Dashboard](screenshots/dashboard.png)

## Features

- Brute-force detection
- Port scan detection
- Real-time SOC dashboard
- Threat distribution visualization
- Duplicate alert suppression
- REST API integration
- Security event simulation

## Architecture

    Security Events
          |
          v
    FastAPI Backend
          |
          v
    Detection Engine
          |
          v
    Security Alerts
          |
          v
    SOC Dashboard

## Detection Rules

| Threat | Detection Threshold |
|---|---|
| Brute Force | 5 failed logins in 60 seconds |
| Port Scan | 10 distinct ports in 60 seconds |

## Installation

```bash
git clone https://github.com/mizzsx/SentinelX.git
cd SentinelX
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Start the backend:

```bash
python -m uvicorn main:app --reload
```

Open the dashboard:

http://127.0.0.1:8000/

API documentation:

http://127.0.0.1:8000/docs

Run the simulator in a second terminal:

```bash
python simulator.py
```

## Roadmap

- [x] Threat detection engine
- [x] FastAPI backend
- [x] Event simulator
- [x] SOC dashboard
- [ ] Persistent SQLite database
- [ ] MITRE ATT&CK mapping
- [ ] Live network monitoring
- [ ] Threat intelligence integration
- [ ] Authentication
- [ ] Automated testing
- [ ] Docker support

## Disclaimer

SentinelX is an educational defensive cybersecurity
prototype. Only monitor systems and networks you own
or have explicit authorization to monitor.

The current version uses simulated security events
and temporary in-memory storage. It is not intended
for production deployment.

## Author

Developed by [mizzsx](https://github.com/mizzsx).
