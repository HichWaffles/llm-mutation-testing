import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import operator

def _parse_filesize(value):
    units = {
        'k': lambda x: x * 1e3,
        'K': lambda x: x * 1e3,
        'm': lambda x: x * 1e6,
        'M': lambda x: x * 1e6,
        'g': lambda x: x * 1e9,
        'G': lambda x: x * 1e9,
        't': lambda x: x * 1e12,
        'T': lambda x: x * 1e12,
        'p': lambda x: x * 1e15,
        'P': lambda x: x * 1e15,
        'e': lambda x: x * 1e18,
        'E': lambda x: x * 1e18,
        'z': lambda x: x * 1e21,
        'Z': lambda x: x * 1e21,
        'y': lambda x: x * 1e24,
        'Y': lambda x: x * 1e24,
    }
    if value[-1] in units:
        return int(float(value[:-1]) * units[value[-1]](1))
    elif value.endswith('iB'):
        for unit, func in units.items():
            if f'i{unit}b' == value.lower()[-3:]:
                return int(func(int(value[:value.index(unit)])))
    else:
        try:
            return int(value)
        except ValueError:
            pass
    raise ValueError(f"Invalid filesize format '{value}'")




