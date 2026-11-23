import operator
import pytest
from hypothesis import given, strategies as st

from youtube_dl.utils import _match_one, parse_filesize

# ----------------------------------------------------------------------
# Helper to build filter strings for numeric comparisons
def make_filter(key: str, op: str, value: str) -> str:
    return f"{key}{op}{value}"


# ----------------------------------------------------------------------
# Basic numeric comparison tests
@pytest.mark.parametrize(
    "filter_part, dct, expected",
    [
        ("size>1000", {"size": 1500}, True),
        ("size<=2000", {"size": 2000}, True),
        ("size<500", {"size": 500}, False),
        ("size=1000", {"size": 1000}, True),
        ("size!=1000", {"size": 999}, True),
        ("size>1000", {"size": None}, None),          # no ? – returns None
        ("size>?1000", {"size": None}, "?"),          # ? before value – returns captured group
    ],
)
def test_numeric_comparisons(filter_part, dct, expected):
    assert _match_one(filter_part, dct) == expected


# ----------------------------------------------------------------------
# String handling – equality and inequality only
@pytest.mark.parametrize(
    "filter_part, dct, expected",
    [
        ("title='abc'", {"title": "abc"}, True),
        ('title="abc"', {"title": "abc"}, True),
        ("title=abc", {"title": "abc"}, True),
        ("title!=def", {"title": "abc"}, True),
        ("title='a\\'b'", {"title": "a'b"}, True),   # escaped single quote
        ("title=\"a\\\"b\"", {"title": 'a"b'}, True),# escaped double quote
    ],
)
def test_string_equality(filter_part, dct, expected):
    assert _match_one(filter_part, dct) is expected


def test_string_invalid_operator():
    # Only = and != are allowed for string values
    with pytest.raises(ValueError) as exc:
        _match_one("title>abc", {"title": "abc"})
    assert "Operator > does not support string values" in str(exc.value)


# ----------------------------------------------------------------------
# When the original field is a string but the filter provides a numeric literal,
# the function should treat it as a string comparison and reject non‑equality ops.
def test_string_field_with_numeric_literal_raises():
    with pytest.raises(ValueError) as exc:
        _match_one("size>50", {"size": "100"})  # actual value is a string
    assert "Operator > does not support string values" in str(exc.value)


# ----------------------------------------------------------------------
# Filesize parsing – the helper is exercised via the comparison logic
def test_filesize_parsing():
    # 1MiB = 1024*1024 bytes
    one_mib = 1024 * 1024
    assert _match_one("size>1MiB", {"size": 2 * one_mib}) is True
    assert _match_one("size<=1MiB", {"size": one_mib}) is True
    # without unit, plain integer works as well
    assert _match_one("size>1000", {"size": 1500}) is True


# ----------------------------------------------------------------------
# Unary operators
@pytest.mark.parametrize(
    "filter_part, dct, expected",
    [
        ("flag", {"flag": True}, True),          # bool True → True
        ("flag", {"flag": False}, False),        # bool False → False
        ("flag", {"flag": 0}, True),             # non‑bool, not None → True
        ("flag", {}, False),                     # missing key → False
        ("!flag", {"flag": False}, True),        # bool False → True
        ("!flag", {"flag": True}, False),        # bool True → False
        ("!flag", {}, True),                     # missing key → True (None)
        ("!flag", {"flag": 0}, False),           # non‑bool, not None → False
    ],
)
def test_unary_operators(filter_part, dct, expected):
    assert _match_one(filter_part, dct) is expected


# ----------------------------------------------------------------------
# Invalid filter strings raise ValueError
@pytest.mark.parametrize(
    "filter_part",
    [
        "invalid!!",
        "size>>100",
        "",
    ],
)
def test_invalid_filters_raise(filter_part):
    with pytest.raises(ValueError):
        _match_one(filter_part, {})


# ----------------------------------------------------------------------
# Property‑based test for numeric comparisons (only non‑negative comparison values)
@given(
    key=st.sampled_from(["x", "y", "z"]),
    op=st.sampled_from(list("< <= > >= = !=".split())),
    actual=st.integers(min_value=-10_000, max_value=10_000),
    comp=st.integers(min_value=0, max_value=10_000),  # non‑negative to match regex
)
def test_numeric_comparison_property(key, op, actual, comp):
    # Build a filter that will be parsed as a numeric comparison
    filter_part = f"{key}{op}{comp}"
    dct = {key: actual}
    # Expected result using the same operator mapping as the implementation
    op_func = {
        "<": operator.lt,
        "<=": operator.le,
        ">": operator.gt,
        ">=": operator.ge,
        "=": operator.eq,
        "!=": operator.ne,
    }[op]
    expected = op_func(actual, comp)
    assert _match_one(filter_part, dct) is expected
