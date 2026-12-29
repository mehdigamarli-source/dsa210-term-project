"""Combine the calendar, Telegram activity and Google Fit steps into one daily table."""
from pathlib import Path

import numpy as np
import pandas as pd

import config
from periods import build_calendar

ROOT = Path(__file__).resolve().parent.parent
FIT_DAILY = ROOT / "data/raw/fit/Takeout/Fit/Показатели ежедневной активности/Показатели ежедневной активности.csv"


def telegram_daily():
    log = pd.read_csv(ROOT / "data/interim/telegram_messages.csv")
    t = pd.to_datetime(log["unix_time"], unit="s", utc=True).dt.tz_convert(config.TIMEZONE)
    shifted = t - pd.Timedelta(hours=config.DAY_START_HOUR)
    log["date"] = shifted.dt.date
    # clock hour measured from DAY_START_HOUR: 05:00 -> 5.0, 23:30 -> 23.5, 02:00 -> 26.0
    log["hour"] = shifted.dt.hour + shifted.dt.minute / 60 + config.DAY_START_HOUR
    log["clock_hour"] = t.dt.hour

    mine = log[log["from_me"]]
    g = mine.groupby("date")
    daily = pd.DataFrame({
        "msgs_sent": g.size(),
        "late_night_sent": g["clock_hour"].apply(lambda h: (h < 4).sum()),
        "first_msg_hour": g["hour"].min(),
        "last_msg_hour": g["hour"].max(),
        "active_hours": g["clock_hour"].nunique(),
        "group_share": g["chat_type"].apply(lambda c: (c == "group").mean()),
        "chats_active": g["chat"].nunique(),
    })
    daily["msgs_received"] = log[~log["from_me"]].groupby("date").size()
    return daily.reset_index()


def fit_daily():
    fit = pd.read_csv(FIT_DAILY)
    fit = fit.rename(columns={"Дата": "date", "Число шагов": "steps",
                              "Минуты активности": "active_minutes"})
    fit["date"] = pd.to_datetime(fit["date"]).dt.date
    return fit[["date", "steps", "active_minutes"]]


def build():
    cal = build_calendar()
    df = cal.merge(telegram_daily(), on="date", how="left").merge(fit_daily(), on="date", how="left")
    for col in ["msgs_sent", "late_night_sent", "msgs_received", "active_hours", "chats_active"]:
        df[col] = df[col].fillna(0).astype(int)
    # a bedtime/wake estimate only makes sense on days with enough messages
    quiet = df["msgs_sent"] < 5
    df.loc[quiet, ["first_msg_hour", "last_msg_hour"]] = np.nan
    return df


if __name__ == "__main__":
    df = build()
    out = ROOT / "data/processed/daily.csv"
    df.to_csv(out, index=False)
    print(f"{len(df)} days saved to {out}\n")
    cols = ["msgs_sent", "msgs_received", "late_night_sent", "last_msg_hour",
            "first_msg_hour", "active_hours", "group_share", "steps"]
    print(df.groupby("period")[cols].median().round(2).T)
    print("\nmissing values per column:\n", df[cols].isna().sum())
