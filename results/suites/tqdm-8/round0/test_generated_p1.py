import pytest
from tqdm._tqdm import tqdm

def test_format_meter_no_total():
    result = tqdm.format_meter(5, None, 10)
    assert result == '5it [00:10,  2.00s/it]'

def test_format_meter_with_total():
    result = tqdm.format_meter(5, 10, 10)
    assert result == ' 50%|█████     | 5/10 [00:10<00:10,  2.00s/it]'

def test_format_meter_with_total_and_ascii():
    result = tqdm.format_meter(5, 10, 10, ascii=True)
    assert result == ' 50%|#####     | 5/10 [00:10<00:10,  2.00s/it]'

