import re
import sys
import json
import os


def parse_log(file_path, threshold):
    if not os.path.exists(file_path):
        print("Log file not found.")
        return

    ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
    ip_count = {}

    try:
        with open(file_path, "r") as f:
            for line in f:
                if "Failed password" in line:
                    ips = re.findall(ip_pattern, line)

                    for ip in ips:
                        ip_count[ip] = ip_count.get(ip, 0) + 1

    except Exception as e:
        print("Error reading file:", e)
        return

    flagged = {ip: count for ip, count in ip_count.items() if count >= threshold}

    os.makedirs("output", exist_ok=True)

    with open("output/flagged_ips.json", "w") as f:
        json.dump(flagged, f, indent=4)

    print("Flagged IPs saved to output/flagged_ips.json")


def main():
    if len(sys.argv) != 3:
        print("Usage: python siem_lite.py <logfile> <threshold>")
        return

    file_path = sys.argv[1]

    try:
        threshold = int(sys.argv[2])
    except ValueError:
        print("Threshold must be an integer.")
        return

    parse_log(file_path, threshold)


if __name__ == "__main__":
    main()