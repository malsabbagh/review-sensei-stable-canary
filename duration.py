"""Small synthetic fixture for stable release qualification."""

def minutes_to_seconds(minutes: int) -> int:
    """Convert whole minutes to seconds."""
    return minutes * 60


def hours_to_seconds(hours: int) -> int:
    """Convert whole hours to seconds."""
    if isinstance(hours, bool) or not isinstance(hours, int):
        raise TypeError("hours must be an integer")
    if hours < 0:
        raise ValueError("hours must be non-negative")
    return hours * 3600
