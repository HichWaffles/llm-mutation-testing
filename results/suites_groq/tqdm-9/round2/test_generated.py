import re
import sys
import pytest
from hypothesis import given, strategies as st

# Import the functions/classes under test
from tqdm._tqdm import format_sizeof, tqdm


# ----------------------------------------------------------------------
# Tests for format_sizeof
# ----------------------------------------------------------------------
@pytest.mark.parametrize(
    "num,expected",
    [
        # Below 9.995 -> 2 decimal places, no unit
        (1, "1.00"),
        (5.432, "5.43"),
        (9.994, "9.99"),
        # Exactly at 9.995 -> falls to next branch (2.1f)
        (9.995, "10.0"),
        # Between 9.995 and 99.95 -> 1 decimal place, no unit
        (10, "10.0"),
        (55.55, "55.5"),          # rounding to one decimal (bankers rounding)
        (99.94, "99.9"),
        # Exactly at 99.95 -> next branch (3.0f)
        (99.95, "100"),
        # Between 99.95 and 999.95 -> no decimals, no unit
        (100, "100"),
        (555.5, "556"),
        (999.94, "1000"),
        # Exactly at 999.95 -> scales to K
        (999.95, "1.00K"),
        # Scaling to K, M, G, etc.
        (1500, "1.50K"),
        (1_234_567, "1.23M"),
        (9_999_999, "10.0M"),
        (123_456_789, "123M"),
        (999_950_000, "1.00G"),
        (1_234_567_890_123, "1.23T"),
        (9_999_999_999_999, "10.0T"),
        (1_234_567_890_123_456_789, "1.23E"),
        (9_999_999_999_999_999_999, "10.0E"),
        # Very large number beyond Z -> Y suffix
        (1e30, "1000000.0Y"),
        (9.9e30, "9900000.0Y"),
    ],
)
def test_format_sizeof_known_values(num, expected):
    """Check that known inputs produce the exact expected string."""
    assert format_sizeof(num) == expected


def test_format_sizeof_suffix_and_negative():
    """Suffix should be appended unchanged; negative numbers keep sign."""
    assert format_sizeof(-1234, suffix="B") == "-1.23KB"
    # When the absolute value is small, sign appears before the number
    assert format_sizeof(-5.5, suffix="B") == "-5.50B"
    # Zero is not a valid input per doc, but function will treat it as < 9.995
    assert format_sizeof(0) == "0.00"


@given(st.floats(min_value=1, max_value=1e30, allow_nan=False, allow_infinity=False))
def test_format_sizeof_roundtrip_property(num):
    """
    Property: the formatted string, when parsed back and scaled by the unit,
    approximates the original number within the rounding error.
    """
    s = format_sizeof(num)
    # Separate numeric part and unit (unit may be empty)
    m = re.fullmatch(r"(?P<num>-?[0-9]*\.?[0-9]+)(?P<unit>[KMGTPEZY]?)(?P<suffix>.*)", s)
    assert m is not None, f"Unexpected format: {s}"
    num_part = float(m.group("num"))
    unit = m.group("unit")
    # Map unit to exponent ('' -> 0, K->1, M->2, ..., Y->8)
    units = ["", "K", "M", "G", "T", "P", "E", "Z", "Y"]
    exponent = units.index(unit) if unit in units else 0
    reconstructed = num_part * (1000 ** exponent)
    # The reconstruction should be close to the original number.
    # Allow a relative tolerance of 0.5% to account for rounding.
    assert reconstructed == pytest.approx(num, rel=5e-3)


# ----------------------------------------------------------------------
# Tests for tqdm.__len__
# ----------------------------------------------------------------------
def test_len_with_iterable():
    """When an iterable is provided, __len__ returns its length."""
    data = list(range(7))
    bar = tqdm(iterable=data, total=100)
    assert len(bar) == len(data) == 7


def test_len_with_empty_iterable_uses_total():
    """An empty iterable is falsy, so __len__ should fall back to total."""
    bar = tqdm(iterable=[], total=42)
    assert len(bar) == 42


def test_len_without_iterable_uses_total():
    """When iterable is None, __len__ returns total."""
    bar = tqdm(iterable=None, total=13)
    assert len(bar) == 13


def test_len_without_iterable_and_total_raises_type_error():
    """When both iterable and total are None, __len__ returns None,
    which causes Python's len() to raise TypeError."""
    bar = tqdm(iterable=None, total=None)
    with pytest.raises(TypeError):
        _ = len(bar)


def test_len_with_non_sequence_iterable_raises_type_error():
    """
    If an iterable that does not support len() is passed, __len__ should raise
    TypeError when accessed.
    """
    gen = (i for i in range(5))  # generator, no __len__
    bar = tqdm(iterable=gen, total=5)
    with pytest.raises(TypeError):
        _ = len(bar)
