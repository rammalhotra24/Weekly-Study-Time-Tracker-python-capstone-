
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FILE = "study_log.csv"

# Sample records (10 sessions, 3 subjects, 7 days)
sample_data = [
    [1, "Python", 45],
    [1, "Math", 30],
    [2, "Python", 60],
    [2, "Physics", 40],
    [3, "Math", 50],
    [4, "Physics", 35],
    [5, "Python", 55],
    [5, "Math", 25],
    [6, "Physics", 45],
    [7, "Python", 30]
]

# Create CSV file if it does not exist
try:
    f = open(FILE, "r")
    f.close()
except FileNotFoundError:
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["day", "subject", "minutes"])
        writer.writerows(sample_data)


# Class for one study session
class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes


# Add a new study session
def add_session():
    try:
        day = int(input("Enter day (1-7): "))

        if day < 1 or day > 7:
            print("Invalid day! Enter 1 to 7.")
            return

        subject = input("Enter subject: ").strip()

        if subject == "":
            print("Subject cannot be empty!")
            return

        minutes = int(input("Enter study minutes: "))

        if minutes <= 0:
            print("Minutes must be positive!")
            return

        session = StudySession(day, subject, minutes)

        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                session.day,
                session.subject,
                session.minutes
            ])

        print("Session saved successfully!")

    except ValueError:
        print("Invalid input! Please enter whole numbers.")


# Read saved sessions
def load_sessions():
    records = []

    try:
        with open(FILE, "r") as f:
            reader = csv.DictReader(f)

            for row in reader:
                records.append({
                    "day": int(row["day"]),
                    "subject": row["subject"],
                    "minutes": int(row["minutes"])
                })

    except FileNotFoundError:
        print("CSV file not found!")

    except (ValueError, KeyError):
        print("Invalid data in CSV file!")

    return records


# Display all saved sessions
def view_sessions():
    records = load_sessions()

    if len(records) == 0:
        print("No sessions found.")
        return

    print("\nDAY\tSUBJECT\tMINUTES")

    for r in records:
        print(r["day"], "\t", r["subject"], "\t", r["minutes"])


# Show study time summary
def show_summary():
    records = load_sessions()

    if len(records) == 0:
        print("No records available.")
        return

    minutes = np.array([r["minutes"] for r in records])

    print("\nTotal study time:", np.sum(minutes), "minutes")
    print("Average per session:", np.mean(minutes), "minutes")
    print("Longest session:", np.max(minutes), "minutes")

    df = pd.DataFrame(records)

    print("\nTotal minutes by subject:")
    print(df.groupby("subject")["minutes"].sum())

    print("\nTotal minutes by day:")
    print(df.groupby("day")["minutes"].sum())


# Display two charts
def show_charts():
    records = load_sessions()

    if len(records) == 0:
        print("No records available for charts.")
        return

    df = pd.DataFrame(records)

    # Bar chart by subject
    subject_data = df.groupby("subject")["minutes"].sum()

    subject_data.plot(kind="bar")
    plt.title("Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Total Minutes")
    plt.show()

    # Line chart by day
    day_data = df.groupby("day")["minutes"].sum()

    day_data.plot(kind="line", marker="o")
    plt.title("Study Time by Day")
    plt.xlabel("Day (1 = Monday)")
    plt.ylabel("Total Minutes")
    plt.xticks(range(1, 8))
    plt.grid()
    plt.show()


# Main menu
while True:
    print("\n===== STUDY TIME TRACKER =====")
    print("1. Add Study Session")
    print("2. View Saved Sessions")
    print("3. Show Summary")
    print("4. Display Charts")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_session()

    elif choice == "2":
        view_sessions()

    elif choice == "3":
        show_summary()

    elif choice == "4":
        show_charts()

    elif choice == "5":
        print("Thank you for using Study Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
