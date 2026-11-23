import pytest
from tqdm._tqdm import format_sizeof, tqdm

# ---------- format_sizeof tests ----------

def test_format_sizeof_branch_small():
    # < 9.995 -> 2 decimal places, no unit
    assert format_sizeof(5.123) == "5.12"
    assert format_sizeof(0.9995) == "1.00"  # rounding up


def test_format_sizeof_branch_mid():
    # 9.995 <= x < 99.95 -> 1 decimal place, no unit
    assert format_sizeof(55.5) == "55.5"
    assert format_sizeof(9.995) == "10.0"  # boundary rounds up


def test_format_sizeof_branch_large():
    # 99.95 <= x < 999.95 -> integer format, no unit
    assert format_sizeof(555) == "555"
    assert format_sizeof(999.94) == "1000"  # rounding up at the edge


def test_format_sizeof_crosses_to_kilo():
    # 1000 should be formatted as 1.00K
    assert format_sizeof(1000) == "1.00K"
    # with suffix
    assert format_sizeof(1000, suffix="B") == "1.00KB"


def test_format_sizeof_uses_Y_unit_not_mutated():
    # Choose a number that forces the loop to exceed the 'Z' unit.
    # After 7 divisions by 1000 it becomes >= 999.95, so the loop continues
    # and the final fallback uses the 'Y' unit.
    large_num = 1234 * (1000 ** 7)
    result = format_sizeof(large_num)
    # The correct unit is 'Y' (uppercase) and no stray characters.
    assert result.endswith("Y")
    assert "XXYXX" not in result  # catches mutant M1
    assert "y" not in result       # catches mutant M2


def test_format_sizeof_uses_Y_unit_with_suffix():
    large_num = 2500 * (1000 ** 7)
    result = format_sizeof(large_num, suffix="B")
    assert result.endswith("YB")
    assert "XXYXX" not in result
    assert "y" not in result


# ---------- tqdm.__len__ tests ----------

def test_len_returns_iterable_length_precedence():
    it = [1, 2, 3, 4]
    bar = tqdm(iterable=it, total=10)
    assert len(bar) == len(it) == 4


def test_len_returns_total_when_iterable_is_none():
    bar = tqdm(iterable=None, total=7)
    assert len(bar) == 7


def test_len_raises_type_error_when_no_iterable_and_no_total():
    bar = tqdm()  # both iterable and total default to None
    with pytest.raises(TypeError):
        len(bar)


def test_len_propagates_exception_from_iterable_len():
    class BadLen:
        def __len__(self):
            raise RuntimeError("len failed")

    bar = tqdm(iterable=BadLen(), total=5)
    with pytest.raises(RuntimeError, match="len failed"):
        len(bar)


def test_len_uses_total_when_iterable_is_empty_falsy():
    bar = tqdm(iterable=[], total=9)
    assert len(bar) == 9


def test_len_with_non_int_len_result_raises_type_error():
    class FloatLen:
        def __len__(self):
            return 3.14  # not an int

    bar = tqdm(iterable=FloatLen(), total=2)
    with pytest.raises(TypeError):
        len(bar)
