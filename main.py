import argparse
from parser.ssh import parse_ssh_log
from detection.bruteforce import detect_bruteforce
from report import generate_report
from parser.web import parse_web_log
from detection.scan import detect_scan
from report import generate_report

def main():
    parser = argparse.ArgumentParser(description="SOC Log Analyzer")
    parser.add_argument("--log", required=True, help="Log file path")
    parser.add_argument("--type", required=True, choices=["ssh", "web"], help="Log type")

    args = parser.parse_args()

    print("[+] SOC Log Analyzer Started")

    if args.type == "ssh":
        events = parse_ssh_log(args.log)
        alerts = detect_bruteforce(events)
    
    elif args.type == "web":
        events = parse_web_log(args.log)
        alerts = detect_scan(events)

    generate_report(alerts, args.output)

    for alert in alerts:
        print(f"[!] {alert}")

    print("[+] Scan completed")

if __name__ == "__name__":
    main()