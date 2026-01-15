from collections import Counter

THRESHOLD = 5

def detect_bruteforce(events):
    alerts = []

    ips = [e["ip"] for e in events if e["type"] == "failed_login"]
    counts = Counter(ips)

    for ip, count in counts.items():
        if count >= THRESHOLD:
            alerts.append(
                f"Bruteforce detected from {ip} ({count} failed attemps)"
            )
    
    return alerts