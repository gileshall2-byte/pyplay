"""simple calculation of the time spent cruising during a planned cruise"""
from datetime import datetime

CRUISE_START = datetime.fromisoformat("2023-03-01").date()
CRUISE_END = datetime.fromisoformat("2023-06-26").date()
CRUISING_DAYS = 28 * 2
print(f"Total cruising days: {CRUISING_DAYS} days")

days_between = abs((CRUISE_START - CRUISE_END).days)
print(f"{days_between} days between cruise start on {CRUISE_START} and cruise end on {CRUISE_END}")

percentge_of_days_cruising = (CRUISING_DAYS / days_between) * 100
print(f"Percentage of days spent cruising: {percentge_of_days_cruising:.0f}%")
