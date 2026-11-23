def parse_duration(text):
    """'1h30m', '45s', '2m5s' -> seconds. Returns None for anything else."""
    if not text:
        return None
    total, number = 0, ""
    units = {"h": 3600, "m": 60, "s": 1}
    for ch in text.strip().lower():
        if ch.isdigit():
            number += ch
        elif ch in units and number:
            total += int(number) * units[ch]
            number = ""
        else:
            return None
    if number:
        return None
    return total


def clamp(value, low, high):
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))
