
import csv
from datetime import datetime


# Load and validate authentication records
def load_events(filename):
    with open(filename, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required = {"EventID", "Timestamp", "Account", "RecordID"}

        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Required CSV columns are missing.")

        records = list(reader)

        for row_number, event in enumerate(records, start=2):
            for field in required:
                if not event.get(field):
                    raise ValueError(
                        f"Missing {field} on row {row_number}."
                    )

            try:
                timestamp = datetime.fromisoformat(event["Timestamp"])

                if timestamp.utcoffset() is None:
                    raise ValueError("Missing timezone.")

            except ValueError:
                raise ValueError(
                    f"Invalid timestamp on row {row_number}."
                )

        return records


# Detect repeated authentication failures
def detect_repeated_failures(failed_events, threshold=3, window=300):
    accounts = {}
    alerts = []

    for event in failed_events:
        account = event["account"]

        if account not in accounts:
            accounts[account] = []

        accounts[account].append(event)

    for account, failures in accounts.items():
        failures.sort(key=lambda event: event["timestamp"])

        for i in range(len(failures) - threshold + 1):
            first = failures[i]
            last = failures[i + threshold - 1]

            elapsed = (
                last["timestamp"] - first["timestamp"]
            ).total_seconds()

            if elapsed <= window:
                alerts.append({
                    "account": account,
                    "failures": threshold,
                    "elapsed": elapsed,
                    "first_record": first["record_id"],
                    "last_record": last["record_id"]
                })

    return alerts


# Load the dataset and handle input errors
try:
    events = load_events("authentication-events.csv")
except FileNotFoundError:
    print("ERROR: Authentication event file not found.")
    raise SystemExit(1)
except (OSError, ValueError, csv.Error) as error:
    print(f"ERROR: Unable to load event data: {error}")
    raise SystemExit(1)


# Classify authentication events
print(f"Total authentication records: {len(events)}")

successful = 0
failed = 0
other = 0

for event in events:
    if event["EventID"] == "4624":
        successful += 1
    elif event["EventID"] == "4625":
        failed += 1
    else:
        other += 1

print(f"Successful logon records: {successful}")
print(f"Failed logon records: {failed}")
print(f"Other event records: {other}")


# Extract failed authentication events
failed_events = []

for event in events:
    if event["EventID"] == "4625":
        timestamp = datetime.fromisoformat(event["Timestamp"])

        failed_events.append({
            "timestamp": timestamp,
            "account": event["Account"],
            "record_id": event["RecordID"]
        })

print("\nFailed Authentication Timeline")
print("-" * 50)

for event in failed_events:
    print(f'{event["timestamp"]:%Y-%m-%d %H:%M:%S} UTC'
          f' | {event["account"]}'
          f' | Record {event["record_id"]}')


# Execute detection and display findings
alerts = detect_repeated_failures(failed_events)

print("\nSecurity Detection Results")
print("-" * 50)

if alerts:
    for alert in alerts:
        print("ALERT: Repeated authentication failures")
        print(f'Account: {alert["account"]}')
        print(f'Failures: {alert["failures"]}')
        print(f'Elapsed time: {alert["elapsed"]:.2f} seconds')
        print(f'First record: {alert["first_record"]}')
        print(f'Last record: {alert["last_record"]}')
else:
    print("No repeated authentication failures detected.")

print(f"\nTotal alerts: {len(alerts)}")


# Validate detection behavior using the experimental dataset
print("\nDetection Validation Tests")
print("-" * 50)

assert len(detect_repeated_failures([])) == 0
print("PASS: Empty event list")

assert len(detect_repeated_failures(failed_events[:1])) == 0
print("PASS: Isolated authentication failure")

assert len(detect_repeated_failures(failed_events[1:])) == 1
print("PASS: Repeated authentication failures")

assert len(detect_repeated_failures(failed_events, threshold=5)) == 0
print("PASS: Higher detection threshold")

assert len(detect_repeated_failures(failed_events, window=1)) == 0
print("PASS: Shorter detection window")

print("\nAll validation tests passed.")
