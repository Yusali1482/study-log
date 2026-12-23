"""Simple tests for the study tracker.

Run with:
    python3 -m unittest
or:
    python3 -m pytest
"""

import os
import tempfile
import unittest
from datetime import date

import storage


class StudyLogTests(unittest.TestCase):
    def test_add_session_appends_entry(self):
        sessions = []
        session, error = storage.add_session(
            sessions, "Python", "Codecademy", 45, "Practised functions"
        )

        self.assertIsNone(error)
        self.assertEqual(len(sessions), 1)
        self.assertEqual(session["topic"], "Python")
        self.assertEqual(session["resource"], "Codecademy")
        self.assertEqual(session["minutes"], 45)
        self.assertEqual(session["note"], "Practised functions")

    def test_empty_topic_is_rejected(self):
        sessions = []
        session, error = storage.add_session(sessions, "   ", "Codecademy", 30)

        self.assertIsNone(session)
        self.assertEqual(error, "Please enter a topic.")
        self.assertEqual(sessions, [])

    def test_zero_minutes_are_rejected(self):
        sessions = []
        session, error = storage.add_session(sessions, "SQL", "practice project", 0)

        self.assertIsNone(session)
        self.assertEqual(error, "Minutes must be greater than zero.")
        self.assertEqual(sessions, [])

    def test_negative_minutes_are_rejected(self):
        sessions = []
        session, error = storage.add_session(sessions, "HTML/CSS", "Scrimba", -10)

        self.assertIsNone(session)
        self.assertEqual(error, "Minutes must be greater than zero.")
        self.assertEqual(sessions, [])

    def test_date_defaults_to_today(self):
        sessions = []
        session, error = storage.add_session(sessions, "JavaScript", "Scrimba", 20)

        self.assertIsNone(error)
        self.assertEqual(session["date"], date.today().isoformat())

    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            filepath = os.path.join(folder, "sessions.json")
            sessions = []
            storage.add_session(sessions, "SQL", "practice project", 25, "SELECT queries")
            storage.save_sessions(sessions, filepath)

            loaded = storage.load_sessions(filepath)
            self.assertEqual(loaded, sessions)

    def test_load_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            filepath = os.path.join(folder, "missing.json")
            loaded = storage.load_sessions(filepath)
            self.assertEqual(loaded, [])

    def test_total_minutes(self):
        sessions = [
            {"topic": "Python", "minutes": 30, "date": "2026-12-20"},
            {"topic": "SQL", "minutes": 45, "date": "2026-12-21"},
        ]
        self.assertEqual(storage.total_minutes(sessions), 75)

    def test_minutes_by_topic(self):
        sessions = [
            {"topic": "Python", "minutes": 30, "date": "2026-12-20"},
            {"topic": "Python", "minutes": 15, "date": "2026-12-21"},
            {"topic": "SQL", "minutes": 40, "date": "2026-12-21"},
        ]
        totals = storage.minutes_by_topic(sessions)
        self.assertEqual(totals["Python"], 45)
        self.assertEqual(totals["SQL"], 40)

    def test_last_7_days_total(self):
        today = date(2026, 12, 23)
        sessions = [
            {"topic": "Python", "minutes": 20, "date": "2026-12-23"},
            {"topic": "SQL", "minutes": 15, "date": "2026-12-17"},
            {"topic": "HTML/CSS", "minutes": 40, "date": "2026-12-16"},
        ]
        # 17 December is six days before 23 December, so it still counts.
        # 16 December is outside the last 7 days.
        self.assertEqual(storage.last_7_days_minutes(sessions, today=today), 35)

    def test_format_duration(self):
        self.assertEqual(storage.format_duration(45), "45 minutes")
        self.assertEqual(storage.format_duration(60), "1 hour")
        self.assertEqual(storage.format_duration(90), "1 hour and 30 minutes")
        self.assertEqual(storage.format_duration(125), "2 hours and 5 minutes")

    def test_recent_sessions_newest_first(self):
        sessions = [
            {"topic": "Python", "minutes": 20, "date": "2026-12-21"},
            {"topic": "SQL", "minutes": 30, "date": "2026-12-22"},
            {"topic": "JavaScript", "minutes": 25, "date": "2026-12-23"},
        ]
        recent = storage.recent_sessions(sessions, limit=2)
        self.assertEqual(len(recent), 2)
        self.assertEqual(recent[0]["topic"], "JavaScript")
        self.assertEqual(recent[1]["topic"], "SQL")


if __name__ == "__main__":
    unittest.main()
