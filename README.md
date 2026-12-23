# Coding study tracker

This is a small command-line project I built to keep a record of my coding practice while preparing for a software engineering apprenticeship.

It lets me log a study session, look back at recent sessions, and see a simple summary of time spent. Everything is saved in a local JSON file, so there is no account, website, or extra install.

## What it does

From a numbered menu you can:

1. Log a study session with a topic, resource, minutes studied, an optional note, and a date (today is used if you leave the date blank).
2. View recent sessions in a readable list.
3. View a summary with total time studied, a breakdown by topic, and the total for the last 7 days.

Sessions are stored in `study_sessions.json`. The file is created the first time you save a session. Topics cannot be empty, and minutes must be a whole number greater than zero.

## How to run it

You need Python 3.10 or newer. No extra packages are required.

```bash
python3 study_log.py
```

Then choose an option from the menu. Type `4` when you want to quit.

## How to run the tests

```bash
python3 -m unittest
```

The tests also run with pytest if you already have it installed:

```bash
python3 -m pytest
```

## Python basics this practises

- Functions that each do one small job
- Reading and writing files, including JSON
- Working with dates
- Checking user input before saving it
- Writing simple `unittest` tests, including tests that use a temporary file

## Ideas for later

- Let me edit or delete a session if I type something wrong
- Filter the recent list by topic, for example only Python
- Show a weekly goal, such as 5 hours of study

## Project files

- `study_log.py` — the menu and the questions asked in the terminal
- `storage.py` — loading, saving, validation, and summary helpers
- `test_study_log.py` — the unit tests
- `study_sessions.json` — created on your computer when you log a session (not committed to Git)
