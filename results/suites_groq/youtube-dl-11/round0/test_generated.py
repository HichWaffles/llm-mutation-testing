import pytest
from hypothesis import given, strategies as st

from youtube_dl.utils import str_to_int, compat_str


def test_non_string_inputs_are_returned_unchanged():
    # integers, floats, None, list, dict, bytes, custom objects
    for value in [
        123,
        3.14,
        None,
        [1, 2, 3],
        {"a": 1},
        b"123",
        object(),
    ]:
        assert str_to_int(value) is value


def test_string_without_punctuation_is_converted():
    assert str_to_int("0") == 0
    assert str_to_int("42") == 42
    assert str_to_int("-7") == -7
    assert str_to_int("   99   ") == 99  # int() tolerates surrounding whitespace


def test_string_with_commas_periods_and_plus_are_cleaned():
    assert str_to_int("1,234") == 1234
    assert str_to_int("1.234") == 1234
    assert str_to_int("+567") == 567
    assert str_to_int("1,2.3+4") == 1234
    # combination with negative sign (minus is not stripped)
    assert str_to_int("-1,2.3+4") == -1234


def test_string_subclass_is_processed():
    class MyStr(str):
        pass

    s = MyStr("9,8+7")
    assert isinstance(s, compat_str)  # sanity
    assert str_to_int(s) == 987


def test_invalid_string_raises_ValueError():
    # After stripping punctuation, the string is empty -> int() raises
    with pytest.raises(ValueError):
        str_to_int(",.+")
    # Non‑numeric characters remain -> int() raises
    with pytest.raises(ValueError):
        str_to_int("12a3")
    # Only a plus sign (removed) leaves empty string
    with pytest.raises(ValueError):
        str_to_int("+")


@given(st.integers(), st.data())
def test_round_trip_via_random_punctuation(n, data):
    """
    For any integer n, embed commas, periods and plus signs arbitrarily into its
    decimal representation (preserving a leading minus sign if present). The
    function should recover the original integer.
    """
    abs_str = str(abs(n))
    chars = []
    for ch in abs_str:
        chars.append(ch)
        # Randomly decide whether to insert a punctuation character after this digit
        if data.draw(st.booleans()):
            chars.append(data.draw(st.sampled_from([",", ".", "+"])))
    # Possibly prepend a plus sign (which will be stripped)
    if data.draw(st.booleans()):
        chars.insert(0, "+")
    # Add minus sign if the original number was negative
    if n < 0:
        chars.insert(0, "-")
    noisy = "".join(chars)

    # Ensure the noisy string is still a compat_str (it is)
    assert isinstance(noisy, compat_str)

    # The function should return the original integer
    assert str_to_int(noisy) == n
