from collections import defaultdict, deque
from datetime import datetime, timezone
from time import monotonic


class DetectionEngine:

    def __init__(self):
        self.history = defaultdict(deque)
        self.last_alert = {}

    def analyze(self, event):

        now = monotonic()

        key = (
            event["type"],
            event["source_ip"],
            event["destination_ip"]
        )

        history = self.history[key]
        history.append((now, event.get("port")))

        # Remove events older than 60 seconds
        while history and now - history[0][0] > 60:
            history.popleft()

        threat = None

        # Brute-force detection
        if event["type"] == "login_failure":
            if len(history) >= 5:
                threat = "Possible brute-force attack"

        # Port scan detection
        elif event["type"] == "connection":
            ports = {port for _, port in history}

            if len(ports) >= 10:
                threat = "Possible port scan"

        if not threat:
            return None

        # Prevent duplicate alerts
        previous = self.last_alert.get(key)

        if previous is not None and now - previous < 60:
            return None

        self.last_alert[key] = now

        return {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),
            "threat": threat,
            "source_ip": event["source_ip"],
            "destination_ip": event["destination_ip"],
            "severity": "HIGH"
        }
