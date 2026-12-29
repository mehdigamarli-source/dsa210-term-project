"""Turn a Telegram Desktop export (result.json) into an anonymous message log.

Only four things are kept per message: when it was sent, whether I sent it,
the chat type, and a meaningless chat label. Names and text are dropped.
"""
import json
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def find_my_id(chats):
    """My user id is the sender in 'saved_messages'; otherwise the sender found in most chats."""
    for chat in chats:
        if chat.get("type") == "saved_messages":
            ids = Counter(m.get("from_id") for m in chat["messages"] if m.get("from_id"))
            if ids:
                return ids.most_common(1)[0][0]
    presence = Counter()
    for chat in chats:
        presence.update({m.get("from_id") for m in chat["messages"] if m.get("from_id")})
    return presence.most_common(1)[0][0]


def parse(path):
    data = json.load(open(path, encoding="utf-8"))
    chats = [c for c in data["chats"]["list"] if c.get("type") != "saved_messages"]
    my_id = find_my_id(data["chats"]["list"])
    rows = []
    for i, chat in enumerate(chats, start=1):
        label = f"chat_{i:03d}"
        kind = "private" if chat.get("type") == "personal_chat" else "group"
        for m in chat["messages"]:
            if m.get("type") != "message":
                continue  # skip service events (joins, pins, calls)
            rows.append({
                "unix_time": int(m["date_unixtime"]),
                "from_me": m.get("from_id") == my_id,
                "chat_type": kind,
                "chat": label,
            })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else ROOT / "data/raw/telegram/result.json"
    log = parse(src)
    out = ROOT / "data/interim/telegram_messages.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    log.to_csv(out, index=False)
    print(f"{len(log):,} messages, {log['from_me'].mean():.0%} sent by me, saved to {out}")
