"""An interesting way to look at time on Earth,
mapping geological and historical events to a human lifespan."""

from datetime import datetime, timedelta, timezone

DAYS_IN_YEAR = 365.25  # Including leap years
HUMAN_LIFESPAN_YEARS = 90
NOW = datetime.now(tz=timezone.utc)

EVENTS_YEARS_FROM_NOW = {
    "Earth Creation": -4_500_000_000,
    "First Life": -3_800_000_000,
    "First Multicellular Life": -600_000_000,
    "First Land Animals": -360_000_000,
    "First Mammals": -200_000_000,
    "Dinosaur Extinction": -66_000_000,
    "First Humans": -300_000,
    "Agriculture Start": -12_000,
    "Pyramids Built": -4_500,
    "Industrial Revolution": -250,
    "Start of WWI": -110,
    "Now": 0,
    "C02 below 150ppm. All life ends": 100_000_000,
    "Earth Destruction": 4_500_000_000,
}

longest_event_name_length = max(len(event) for event in EVENTS_YEARS_FROM_NOW)

EARTH_TO_HUMAN_TIME_RATIO = (HUMAN_LIFESPAN_YEARS /
    (EVENTS_YEARS_FROM_NOW["Earth Destruction"] - EVENTS_YEARS_FROM_NOW["Earth Creation"]))

def timedelta_display(td):
    """Nice string representation of a timedelta."""
    seconds = td.total_seconds()
    years, remainder = divmod(seconds, DAYS_IN_YEAR * 24 * 3600)
    days, remainder = divmod(remainder, 24 * 3600)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    if years >= 1:
        return f"{years:g} years, {days:g} days, {hours:g} hours, {minutes:g} minutes, {seconds:.2f} seconds"
    return f"{days:g} days, {hours:g} hours, {minutes:g} minutes, {seconds:.2f} seconds"

if __name__ == "__main__":
    for event, years_from_now in EVENTS_YEARS_FROM_NOW.items():
        gaia_years = (years_from_now - EVENTS_YEARS_FROM_NOW["Earth Creation"]) * EARTH_TO_HUMAN_TIME_RATIO
        gaia_age = timedelta(days=gaia_years * DAYS_IN_YEAR)
        print(f"{event:{longest_event_name_length+1}}: Gaia is {timedelta_display(gaia_age)}")
