import pytest
from tqdm._tqdm import tqdm


def test_format_meter_rate_fmt_uppercase():
    result = tqdm.format_meter(5, 10, 1, ncols=50, prefix='Test', ascii=False, unit='it', unit_scale=False, rate=2)
    assert 'RATE_FMT' not in result


def test_format_meter_elapsed_uppercase():
    result = tqdm.format_meter(5, 10, 1, ncols=50, prefix='Test', ascii=False, unit='it', unit_scale=False, rate=2)
    assert 'ELAPSED' not in result


def test_format_meter_remaining_uppercase():
    result = tqdm.format_meter(5, 10, 1, ncols=50, prefix='Test', ascii=False, unit='it', unit_scale=False, rate=2)
    assert 'REMAINING' not in result


def test_format_meter_l_bar_uppercase():
    result = tqdm.format_meter(5, 10, 1, ncols=50, prefix='Test', ascii=False, unit='it', unit_scale=False, rate=2)
    assert 'L_BAR' not in result


def test_format_meter_r_bar_uppercase():
    result = tqdm.format_meter(5, 10, 1, ncols=50, prefix='Test', ascii=False, unit='it', unit_scale=False, rate=2)
    assert 'R_BAR' not in result
