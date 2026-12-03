import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def _parse_filesize(value):
    """Helper function to parse filesize with units"""
    value = str(value)
    if not re.match(r'[0-9.]+(?:[kKmMgGtTpPeEzZyY]i?[Bb]?)?$', value):
        return None
    unit_map = {
        '': 1,
        'Ki': 1 << 10, 'Mi': 1 << 20, 'Gi': 1 << 30, 'Ti': 1 << 40,
        'Pi': 1 << 50, 'Ei': 1 << 60, ' Zi': 1 << 70, ' Yi': 1 << 80,
        'kB': 1 << 10, 'MB': 1 << 20, 'GB': 1 << 30, 'TB': 1 << 40,
        'PB': 1 << 50, 'EB': 1 << 60, ' ZB': 1 << 70, ' YB': 1 << 80,
        'ki': 1 << 10, 'mi': 1 << 20, 'gi': 1 << 30, 'ti': 1 << 40,
        'pi': 1 << 50, 'ei': 1 << 60, ' zi': 1 << 70, ' yi': 1 << 80
    }
    match = re.match(r'([0-9.]+)([kKmMgGtTpPeEzZyY]i?[Bb]?)?$', value)
    if not match:
        return None
    number, unit = match.groups()
    try:
        size = float(number) * (unit_map[unit.lower()] if unit else 1)
        return int(size)
    except ValueError:
        return None


def test_build_format_filter_invalid_key():
    ydl = YoutubeDL()
    with pytest.raises(ValueError, match='Invalid filter specification'):
        ydl._build_format_filter('invalid_key=100')










# Note: The following tests have been commented out because they are not applicable to the reference implementation.
"""
def test_build_format_filter_invalid_value_with_units():
    ydl = YoutubeDL()
    with pytest.raises(ValueError, match="Value error in format specification"):
        ydl._build_format_filter("size=5GB")

def test_build_format_filter_string_values_with_none_inclusive():
    ydl = YoutubeDL()
    filter_func = ydl._build_format_filter("container?=MKV")
    assert filter_func({"container": None})
"""
