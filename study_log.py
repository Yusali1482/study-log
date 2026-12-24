"""A simple command-line tracker for coding study sessions.

Run with:
    python3 study_log.py
"""

from datetime import date

import storage

DATA_FILE = "study_sessions.json"


def print_menu():
    """Show the main menu."""
    print()
    print("Coding Study Tracker")
    print("--------------------")
    print("1. Log a study session")
    print("2. View recent sessions")
    print("3. View summary")
    print("4. Quit")


def parse_minutes(text):
    """Turn typed minutes into a whole number, or return an error message."""
    try:
        minutes = int(text)
    except ValueError:
        return None, "Please enter minutes as a whole number, for example 45."

    if minutes <= 0:
        return None, "Minutes must be greater than zero."

    return minutes, None


def parse_date(text):
    """Return a date string. A blank answer means today."""
    cleaned = text.strip()
    if cleaned == "":
        return date.today().isoformat(), None

    try:
        parsed = date.fromisoformat(cleaned)
    except ValueError:
        return None, "Please enter the date as YYYY-MM-DD, or leave it blank for today."

    return parsed.isoformat(), None


def log_session(sessions):
    """Ask for session details, save them, and confirm the result."""
    print()
    print("Log a study session")
    print("Topics might be Python, SQL, HTML/CSS, or JavaScript.")

    topic = input("Topic: ").strip()
    resource = input("Resource (for example Codecademy or a practice project): ").strip()
    minutes_text = input("Minutes studied: ").strip()
    note = input("Short note (optional): ").strip()
    date_text = input("Date (YYYY-MM-DD, blank for today): ").strip()

    minutes, minutes_error = parse_minutes(minutes_text)
    if minutes_error:
        print(minutes_error)
        return

    session_date, date_error = parse_date(date_text)
    if date_error:
        print(date_error)
        return

    if resource == "":
        resource = "Not specified"

    session, error = storage.add_session(
        sessions, topic, resource, minutes, note, session_date
    )
    if error:
        print(error)
        return

    storage.save_sessions(sessions, DATA_FILE)
    print(
        "Saved: "
        + session["topic"]
        + " for "
        + storage.format_duration(session["minutes"])
        + " on "
        + session["date"]
        + "."
    )


def view_recent(sessions):
    """Print recent sessions in a simple table."""
    print()
    if len(sessions) == 0:
        print("No study sessions logged yet.")
        return

    recent = storage.recent_sessions(sessions)
    print("Recent study sessions")
    print(
        "Date".ljust(12)
        + "Topic".ljust(16)
        + "Resource".ljust(22)
        + "Minutes".ljust(10)
        + "Note"
    )
    print("-" * 72)

    for session in recent:
        note = session.get("note", "")
        print(
            session["date"].ljust(12)
            + session["topic"][:15].ljust(16)
            + session["resource"][:21].ljust(22)
            + str(session["minutes"]).ljust(10)
            + note
        )


def view_summary(sessions):
    """Print total time, a topic breakdown, and the last 7 days."""
    print()
    if len(sessions) == 0:
        print("No study sessions logged yet.")
        return

    total = storage.total_minutes(sessions)
    week_total = storage.last_7_days_minutes(sessions)
    topic_totals = storage.minutes_by_topic(sessions)

    print("Study summary")
    print("-------------")
    print("Total time studied: " + storage.format_duration(total))
    print("Last 7 days: " + storage.format_duration(week_total))
    print()
    print("Time by topic:")

    for topic in sorted(topic_totals):
        minutes = topic_totals[topic]
        print("  " + topic + ": " + storage.format_duration(minutes))


def main():
    """Load saved sessions and run the menu until the user quits."""
    sessions = storage.load_sessions(DATA_FILE)
    print("Welcome. Your sessions are saved in " + DATA_FILE + ".")

    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            log_session(sessions)
        elif choice == "2":
            view_recent(sessions)
        elif choice == "3":
            view_summary(sessions)
        elif choice == "4":
            print("Good luck with your studies.")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
