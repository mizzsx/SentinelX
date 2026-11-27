import json
from urllib.request import Request, urlopen

API_URL = "http://127.0.0.1:8000/events"


def send_event(event):

    request = Request(
        API_URL,
        data=json.dumps(event).encode(),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urlopen(request) as response:
        result = json.loads(response.read())

    if result["alert"]:
        print("[ALERT]", result["alert"]["threat"])
    else:
        print("[OK] Event processed")


print("=" * 45)
print("SentinelX Security Event Simulator")
print("=" * 45)


# Test normal network activity
print("\n[1] Testing normal network activity...")

send_event({
    "type": "connection",
    "source_ip": "192.0.2.10",
    "destination_ip": "192.0.2.100",
    "port": 443
})


# Test brute-force detection
print("\n[2] Testing brute-force detection...")

for i in range(5):
    send_event({
        "type": "login_failure",
        "source_ip": "192.0.2.20",
        "destination_ip": "192.0.2.100"
    })


# Test port scan detection
print("\n[3] Testing port scan detection...")

for port in range(8000, 8010):
    send_event({
        "type": "connection",
        "source_ip": "192.0.2.30",
        "destination_ip": "192.0.2.100",
        "port": port
    })


print("\n" + "=" * 45)
print("Simulation completed successfully.")
print("=" * 45)
