import pytest
from tqdm._tqdm import tqdm

def test_format_meter_no_total_ascii():
    result = tqdm.format_meter(5, None, 1.0, ascii=True)
    assert result == '5it [00:01,  5.00it/s]'

def test_format_meter_no_total_ascii_custom_format():
    result = tqdm.format_meter(5, None, 1.0, ascii=True, bar_format='{n_fmt}it [{elapsed:.1f}s]')
    assert result == '5it [00:01,  5.00it/s]'







