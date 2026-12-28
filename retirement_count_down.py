"""Compute the number of work days and work seconds remaining until retirement."""
import time
from datetime import datetime, timedelta

RETIREMENT_DATE = datetime(2025, 12, 31) # last day of working
WORKDAY_START = timedelta(hours=8.5)
LUNCH_START = timedelta(hours=12)
LUNCH_END = timedelta(hours=13.5)
WORKDAY_END = timedelta(hours=17.5)
WORKDAY_LENGTH = (LUNCH_START - WORKDAY_START) + (WORKDAY_END - LUNCH_END)
VACATION_DAYS = [
    datetime(2025, 11, 10),
    datetime(2025, 12, 22),
    datetime(2025, 12, 23),
    datetime(2025, 12, 24),
    datetime(2025, 12, 25),
    datetime(2025, 12, 29),
    datetime(2025, 12, 30),
    datetime(2025, 12, 31),
]

def is_workday(dt: datetime):
    """Return True if the given date is a workday (Monday to Thursday)."""
    if dt.date() in (v.date() for v in VACATION_DAYS):
        return False
    return dt.weekday() < 4  # Monday to Thursday are workdays

def time_worked_today(current_dt: datetime):
    """The ammount of time worked today."""
    if not is_workday(current_dt):
        return timedelta(0)

    start_of_day = current_dt.replace(hour=0, minute=0, second=0, microsecond=0)
    if current_dt < start_of_day + WORKDAY_START:
        return timedelta(0)
    if current_dt <= start_of_day + LUNCH_START:
        return current_dt - start_of_day - WORKDAY_START
    if current_dt <= start_of_day + LUNCH_END:
        return LUNCH_START - WORKDAY_START
    if current_dt <= start_of_day + WORKDAY_END:
        return (LUNCH_START - WORKDAY_START) + (current_dt - start_of_day - LUNCH_END)

    return WORKDAY_LENGTH

def work_time_remaining(current_dt: datetime) -> tuple[int, timedelta]:
    """Return the number of work days and work seconds remaining until retirement."""
    if current_dt > RETIREMENT_DATE:
        return 0, 0

    work_seconds = 0
    work_days = 0

    next_day = current_dt + timedelta(days=1)
    while next_day.date() < RETIREMENT_DATE.date():
        if is_workday(next_day):
            work_seconds += WORKDAY_LENGTH.total_seconds()
            work_days += 1
        next_day += timedelta(days=1)

    # Add remaining work time for today
    if is_workday(current_dt):
        work_seconds += (WORKDAY_LENGTH - time_worked_today(current_dt)).total_seconds()

    return work_days, timedelta(seconds=work_seconds)

if __name__ == "__main__":
    print("\n\nPress Ctrl-C to stop.")
    while True:
        now = datetime.now()
        days, time_remaining = work_time_remaining(now)
        print(
            f'Working time to retirement: {days:,} working days'
            f' or {int(time_remaining.total_seconds() // 3600):,} hours'
            f' or {int(time_remaining.total_seconds() // 60):,} minutes'
            f' or {int(time_remaining.total_seconds()):,} seconds', end='\r'
        )
        time.sleep(1)

