from pathlib import Path


def analyze_logs(filename):
    total_attempts = 0
    success_count = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            total_attempts += 1
            parts = [part.strip() for part in line.split(",")]

            if len(parts) >= 4 and parts[3] == "SUCCESS":
                success_count += 1

    print(f"Total attempts: {total_attempts}")
    print(f"Successful logins: {success_count}")


if __name__ == "__main__":
    log_path = Path(__file__).parent / "logs.txt"
    analyze_logs(log_path)
