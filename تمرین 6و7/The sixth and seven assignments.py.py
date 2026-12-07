# tamrin 6

note = input("Enter your note: ")

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write(note + "\n")

print("Your note has been saved successfully!")

# tamrin 7


from collections import defaultdict
from datetime import datetime

# Store log counts by date and type
daily_logs = defaultdict(lambda: defaultdict(int))

# Store error logs
error_logs = []

# Read the input log file
with open("app.log", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        # Split log information
        parts = line.split(" ", 3)

        if len(parts) < 4:
            continue

        date = parts[0]
        time = parts[1]
        log_type = parts[2]
        message = parts[3]

        # Validate date and time
        try:
            datetime.strptime(
                f"{date} {time}",
                "%Y-%m-%d %H:%M:%S"
            )
        except ValueError:
            continue

        # Count logs by date and type
        daily_logs[date][log_type] += 1

        # Collect error logs
        if log_type == "ERROR":
            error_logs.append(line)


# Save all errors in a separate file
with open("errors.log", "w", encoding="utf-8") as file:
    for error in error_logs:
        file.write(error + "\n")

print("Error logs saved successfully!")


# Get a specific date from the user
selected_date = input("Enter a date (YYYY-MM-DD): ")

print(f"\nLog statistics for {selected_date}:")

if selected_date in daily_logs:
    for log_type, count in daily_logs[selected_date].items():
        print(f"{log_type}: {count}")
else:
    print("No logs found for this date.")


# Find the day with the most errors
if daily_logs:
    error_counts = {
        date: logs.get("ERROR", 0)
        for date, logs in daily_logs.items()
    }

    max_error_date = max(error_counts, key=error_counts.get)

    print("\nDay with the most errors:")
    print(f"Date: {max_error_date}")
    print(f"Total errors: {error_counts[max_error_date]}")

else:
    print("\nNo logs found.")