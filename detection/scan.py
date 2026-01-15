from collections import defaultdict

THRESHOLD = 10 # nombre de requêtes différentes 

def detect_scan(events):
    alerts = []
    paths_by_ip = defaultdict(set)

    for e in events:
        if e["type"] == "web_request":
            paths_by_ip[e["ip"]].add(e["path"])
    
    for ip, paths in paths_by_ip.items():
        if len(paths) >= THRESHOLD:
            alerts.append(
                f"Possible web scan from {ip} ({len(paths)} unique paths requested)"
            )
    
    return alerts