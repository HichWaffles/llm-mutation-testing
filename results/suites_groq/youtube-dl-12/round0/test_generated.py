import pytest
import operator
import string
from hypothesis import given, strategies as st

from youtube_dl.YoutubeDL import YoutubeDL


@pytest.fixture
def ydl():
    # Avoid heavy initialization; we only need the filter builder.
    return YoutubeDL(params={}, auto_init=False)


# ----------------------------------------------------------------------
# Numeric operators
# ----------------------------------------------------------------------
@pytest.mark.parametrize(
    "op_str, py_op",
    [
        ("<", operator.lt),
        ("<=", operator.le),
        (">", operator.gt),
        (">=", operator.ge),
        ("=", operator.eq),
        ("!=", operator.ne),
    ],
)
def test_numeric_operators(ydl, op_str, py_op):
    spec = f"width{op_str}100"
    filt = ydl._build_format_filter(spec)

    # value less than 100
    assert filt({"width": 50}) == py_op(50, 100)
    # value equal to 100
    assert filt({"width": 100}) == py_op(100, 100)
    # value greater than 100
    assert filt({"width": 150}) == py_op(150, 100)


def test_numeric_none_inclusive_true_when_missing_key(ydl):
    # The '?' after the operator makes the filter return a truthy string
    # when the key is absent.
    spec = "height= ?200"
    filt = ydl._build_format_filter(spec)
    # key missing → returns the captured none_inclusive string (truthy)
    assert bool(filt({})) is True
    # key present → normal equality comparison
    assert filt({"height": 200}) is True
    assert filt({"height": 250}) is False
    assert filt({"height": 150}) is False


def test_numeric_with_filesize_suffix(ydl):
    # Use a suffix that requires parse_filesize (e.g., "1k" → 1024)
    spec = "filesize>=1k"
    filt = ydl._build_format_filter(spec)

    # 1500 bytes >= 1024 bytes → True
    assert filt({"filesize": 1500}) is True
    # 500 bytes >= 1024 bytes → False
    assert filt({"filesize": 500}) is False


def test_invalid_numeric_value_raises(ydl):
    # Value that cannot be parsed as int nor as a filesize.
    with pytest.raises(ValueError):
        ydl._build_format_filter("width>=not_a_number")


# ----------------------------------------------------------------------
# String operators
# ----------------------------------------------------------------------
@pytest.mark.parametrize(
    "key, op, value, fmt, expected",
    [
        ("ext", "=", "mp4", {"ext": "mp4"}, True),
        ("ext", "=", "mp4", {"ext": "webm"}, False),
        ("acodec", "^=", "aac", {"acodec": "aac_low"}, True),
        ("acodec", "^=", "aac", {"acodec": "mp3"}, False),
        ("vcodec", "$=", "h264", {"vcodec": "avc_h264"}, True),
        ("vcodec", "$=", "h264", {"vcodec": "avc_hevc"}, False),
        ("protocol", "*=", "http", {"protocol": "https"}, True),
        ("protocol", "*=", "http", {"protocol": "ftp"}, False),
    ],
)
def test_string_operators(ydl, key, op, value, fmt, expected):
    spec = f"{key}{op}{value}"
    filt = ydl._build_format_filter(spec)
    assert filt(fmt) is expected


def test_string_operator_negation(ydl):
    # Negation with '!' before the operator
    spec = "ext! = mp4"
    filt = ydl._build_format_filter(spec)

    assert filt({"ext": "mp4"}) is False
    assert filt({"ext": "webm"}) is True


def test_string_none_inclusive_when_missing_key(ydl):
    # '?' after the operator makes missing keys evaluate to truthy.
    spec = "container$= ?mp4"
    filt = ydl._build_format_filter(spec)

    # key missing → truthy
    assert bool(filt({})) is True
    # key present but does not match → False
    assert filt({"container": "mkv"}) is False
    # key present and matches → True
    assert filt({"container": "mp4"}) is True


def test_invalid_string_spec_raises(ydl):
    with pytest.raises(ValueError):
        ydl._build_format_filter("unknown=foo")


# ----------------------------------------------------------------------
# Property based tests for numeric comparisons
# ----------------------------------------------------------------------
numeric_ops = {
    "<": operator.lt,
    "<=": operator.le,
    ">": operator.gt,
    ">=": operator.ge,
    "=": operator.eq,
    "!=": operator.ne,
}


@given(
    key=st.sampled_from(["width", "height", "tbr", "abr", "vbr", "asr", "fps"]),
    op=st.sampled_from(list(numeric_ops.keys())),
    value=st.integers(min_value=0, max_value=10_000),
    fmt_value=st.integers(min_value=0, max_value=10_000),
)
def test_numeric_property(ydl, key, op, value, fmt_value):
    spec = f"{key}{op}{value}"
    filt = ydl._build_format_filter(spec)
    expected = numeric_ops[op](fmt_value, value)
    assert filt({key: fmt_value}) is expected


# ----------------------------------------------------------------------
# Property based tests for string comparisons (including negation)
# ----------------------------------------------------------------------
string_ops = {
    "=": operator.eq,
    "^=": lambda a, b: a.startswith(b),
    "$=": lambda a, b: a.endswith(b),
    "*=": lambda a, b: b in a,
}


# Allowed characters according to the filter regex: ASCII letters, digits, dot, underscore, hyphen.
_allowed_chars = string.ascii_letters + string.digits + "._-"


@given(
    key=st.sampled_from(["ext", "acodec", "vcodec", "container", "protocol", "format_id"]),
    op=st.sampled_from(list(string_ops.keys())),
    neg=st.booleans(),
    value=st.text(min_size=1, max_size=5, alphabet=_allowed_chars),
    fmt_value=st.text(min_size=1, max_size=10, alphabet=_allowed_chars),
)
def test_string_property(ydl, key, op, neg, value, fmt_value):
    # Build the specification, optionally with negation.
    spec = f"{key}{'!' if neg else ''}{op}{value}"
    filt = ydl._build_format_filter(spec)

    # Compute expected result manually.
    op_func = string_ops[op]
    match = op_func(fmt_value, value)
    expected = not match if neg else match
    assert filt({key: fmt_value}) is expected
