"""Date helpers (copied from src/dates.py) to be importable by PyScript in the browser.
"""
from __future__ import annotations

from datetime import datetime, timedelta


def format_date(d: datetime) -> str:
    return d.strftime("%Y-%m-%d")


def get_date_n_days_ago(n: int) -> str:
    now = datetime.now()
    target = now - timedelta(days=n)
    return format_date(target)


start_date: str = get_date_n_days_ago(3)
end_date: str = get_date_n_days_ago(1)

__all__ = ["format_date", "get_date_n_days_ago", "start_date", "end_date"]
