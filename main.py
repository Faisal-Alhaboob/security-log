from collections import Counter
from pathlib import Path


def analyze_logs(filename):
    total_attempts = 0
    success_count = 0
    fail_count = 0
    ip_counter = Counter()
    fail_user_counter = Counter()

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = [part.strip() for part in line.split(",")]
            if len(parts) < 4:
                continue

            total_attempts += 1
            _, user, ip, status = parts[0], parts[1], parts[2], parts[3]

            ip_counter[ip] += 1

            if status == "SUCCESS":
                success_count += 1
            elif status == "FAIL":
                fail_count += 1
                fail_user_counter[user] += 1

    most_repeated_ip = ip_counter.most_common(1)[0][0] if ip_counter else "None"
    suspicious_users = [
        user for user, count in fail_user_counter.items() if count >= 3
    ]
    suspicious_display = ", ".join(suspicious_users) if suspicious_users else "None"
    unique_ips_count = len(ip_counter)

    print(f"Total Attempts: {total_attempts}")
    print(f"Successful Attempts: {success_count}")
    print(f"Failed Attempts: {fail_count}")
    print(f"Most Repeated IP: {most_repeated_ip}")
    print(f"Suspicious Users: {suspicious_display}")
    print(f"Unique IP Addresses: {unique_ips_count}")


if __name__ == "__main__":
    log_path = Path(__file__).parent / "logs.txt"
    analyze_logs(log_path)
