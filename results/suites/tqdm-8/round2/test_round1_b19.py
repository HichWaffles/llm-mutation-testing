import pytest
from tqdm._tqdm import tqdm

def test_format_meter_with_total_and_ascii():
    result = tqdm.format_meter(5, 10, 0.5, ascii=True)
    assert result == ' 50%|#####     | 5/10 [00:00<00:00, 10.00it/s]'









