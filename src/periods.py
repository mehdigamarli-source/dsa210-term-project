"""Build the daily calendar: one row per day, labelled normal / exam / break."""
from datetime import timedelta
from pathlib import Path
import pandas as pd

import config

ROOT = Path(__file__).resolve().parent.parent


def label_day(day):
    if config.BREAK_START <= day <= config.BREAK_END:
        return "break"
    if config.SEMESTER_START <= day <= config.SEMESTER_END:
        for exam_day in config.EXAMS:
            if exam_day - timedelta(days=config.EXAM_LEAD_DAYS) <= day <= exam_day:
                return "exam"
        return "normal"
    return None  # days outside the study window are dropped


def build_calendar():
    days = pd.date_range(config.BREAK_START, config.DATA_END, freq="D").date
    cal = pd.DataFrame({"date": days})
    cal["period"] = cal["date"].map(label_day)
    cal["exams_today"] = cal["date"].map(lambda d: config.EXAMS.get(d, 0))
    cal["weekday"] = pd.to_datetime(cal["date"]).dt.day_name()
    cal["is_weekend"] = pd.to_datetime(cal["date"]).dt.dayofweek >= 5
    return cal.dropna(subset=["period"]).reset_index(drop=True)


if __name__ == "__main__":
    cal = build_calendar()
    cal.to_csv(ROOT / "data/processed/calendar.csv", index=False)
    print(cal["period"].value_counts())
    print(cal[cal["period"] == "exam"].to_string(index=False))
