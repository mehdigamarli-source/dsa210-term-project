"""Project settings: semester dates and my personal exam dates.

Edit the values here; every other script reads them from this file.
"""
from datetime import date

# Fall 2026 semester (Sabanci University academic calendar, undergraduate)
SEMESTER_START = date(2026, 9, 28)   # first day of classes
SEMESTER_END = date(2026, 12, 31)    # last day of classes

# Summer break at home, before the semester (my own dates)
BREAK_START = date(2026, 6, 6)       # summer break began
BREAK_END = date(2026, 9, 27)       # day before classes began

# My personal exam dates (some days had two exams)
EXAMS = {
    date(2026, 11, 13): 1,
    date(2026, 11, 15): 2,
    date(2026, 11, 16): 2,
    date(2026, 12, 19): 1,
    date(2026, 12, 21): 1,
}

# A day counts as "exam period" if an exam is today or within this many days ahead
EXAM_LEAD_DAYS = 7

# Last day of data (exports were made on this day)
DATA_END = date(2026, 12, 28)

# Time zone used to convert message timestamps to local clock time
TIMEZONE = "Europe/Istanbul"

# A "day" runs from this hour to the same hour next morning, so late-night
# messages count toward the evening they belong to
DAY_START_HOUR = 5
