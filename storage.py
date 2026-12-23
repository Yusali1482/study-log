"""Read, write, and summarise coding study sessions.

Sessions are stored as a list of plain dictionaries in a JSON file.
Each session looks like this:

    {
        "topic": "Python",
        "resource": "Codecademy",
        "minutes": 45,
        "note": "Practised functions",
        "date": "2026-12-23"
    }
"""

import json
import os
from datetime import date, timedelta


def load_sessions(filepath):
    """Return sessions from a JSON file, or an empty list if the file is missing."""
    if not os.path.exists(filepath):
        return []

    with open(filepath, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        return []

    return data


def save_sessions(sessions, filepath):
    """Write the list of sessions to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(sessions, file, indent=2)


def validate_session(topic, minutes):
    """Return an error message if the session is invalid, otherwise None."""
    if topic is None or str(topic).strip() == "":
        return "Please enter a topic."

    if not isinstance(minutes, int):
        return "Minutes must be a whole number."

    if minutes <= 0:
        return "Minutes must be greater than zero."

    return None


def create_session(topic, resource, minutes, note="", session_date=None):
    """Build one session dictionary. The date defaults to today."""
    if session_date is None or str(session_date).strip() == "":
        session_date = date.today().isoformat()

    if resource is None:
        resource = ""
    if note is None:
        note = ""

    return {
        "topic": str(topic).strip(),
        "resource": str(resource).strip(),
        "minutes": minutes,
        "note": str(note).strip(),
        "date": str(session_date).strip(),
    }


def add_session(sessions, topic, resource, minutes, note="", session_date=None):
    """Validate and add a session to the list.

    Returns (session, None) on success, or (None, error_message) on failure.
    """
    error = validate_session(topic, minutes)
    if error:
        return None, error

    session = create_session(topic, resource, minutes, note, session_date)
    sessions.append(session)
    return session, None


def total_minutes(sessions):
    """Add up the minutes from every session."""
    total = 0
    for session in sessions:
        total = total + session["minutes"]
    return total


def format_duration(minutes):
    """Turn a minute count into a readable hours-and-minutes string."""
    hours = minutes // 60
    remaining_minutes = minutes % 60

    if hours == 0:
        if remaining_minutes == 1:
            return "1 minute"
        return str(remaining_minutes) + " minutes"

    if hours == 1:
        hour_text = "1 hour"
    else:
        hour_text = str(hours) + " hours"

    if remaining_minutes == 0:
        return hour_text

    if remaining_minutes == 1:
        minute_text = "1 minute"
    else:
        minute_text = str(remaining_minutes) + " minutes"

    return hour_text + " and " + minute_text


def minutes_by_topic(sessions):
    """Return a dictionary of total minutes for each topic."""
    totals = {}
    for session in sessions:
        topic = session["topic"]
        if topic in totals:
            totals[topic] = totals[topic] + session["minutes"]
        else:
            totals[topic] = session["minutes"]
    return totals


def last_7_days_minutes(sessions, today=None):
    """Add up minutes from today and the previous six days."""
    if today is None:
        today = date.today()

    start_date = today - timedelta(days=6)
    total = 0

    for session in sessions:
        session_date = date.fromisoformat(session["date"])
        if start_date <= session_date <= today:
            total = total + session["minutes"]

    return total


def recent_sessions(sessions, limit=10):
    """Return the most recently logged sessions, newest first."""
    newest_first = list(reversed(sessions))
    return newest_first[:limit]
