import re

FAILED_PATTERN = re.compile(r"Failed password .* from (\d+\.\d+\.\d+\.\d+)")

def parse_ssh_log(filepath):
    events = []

    with open(filepath, "r") as f:
        for line in f:
            match = FAILED_PATTERN.search(line)
            if match:
                events.append({
                    "type": "failed_login",
                    "ip": match.group(1)
                })
    
    return events