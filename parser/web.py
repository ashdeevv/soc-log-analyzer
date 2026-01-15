import re

LOG_PATTERN = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+).+"(?P<method>GET|POST|PUT|DELETE) (?P<path>[^ ]+)'
)

def parse_web_log(filepath):
    events = []

    with open(filepath, "r") as f:
        for line in f:
            match = LOG_PATTERN.search(line)
            if match:
                events.append({
                    "type": "web_request",
                    "ip": match.group("ip"),
                    "method": match.group("method"),
                    "path": match.group("path")
                })

    return events