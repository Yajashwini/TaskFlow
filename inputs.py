from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"


def ask_text(prompt, allow_empty=False):
    """Ask for free text. Re-asks until the value is non-empty (unless allow_empty)."""
    while True:
        value = input(prompt).strip()
        if value or allow_empty:
            return value
        print("This cannot be empty. Please try again.")


def ask_enum(prompt, enum_cls):
    """Ask for one member of an Enum. Accepts 'in-progress', 'in progress' or 'IN_PROGRESS'."""
    names = ", ".join(member.name for member in enum_cls)
    while True:
        raw = input(f"{prompt} ({names}): ").strip().upper()
        normalised = raw.replace("-", "_").replace(" ", "_")
        try:
            return enum_cls[normalised]
        except KeyError:
            print(f"Invalid value. Choose one of: {names}")


def ask_date(prompt):
    """Ask for a date in dd-mm-yyyy format and return a datetime.date."""
    while True:
        raw = input(f"{prompt} (dd-mm-yyyy): ").strip()
        try:
            return datetime.strptime(raw, DATE_FORMAT).date()
        except ValueError:
            print("Invalid date. Use the format dd-mm-yyyy, for example 31-12-2026.")


def ask_int(prompt, low=None, high=None):
    """Ask for a whole number, optionally within [low, high]. Re-asks on bad input."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a number.")
            continue
        if low is not None and value < low:
            print(f"Please enter a number from {low} to {high}.")
            continue
        if high is not None and value > high:
            print(f"Please enter a number from {low} to {high}.")
            continue
        return value
