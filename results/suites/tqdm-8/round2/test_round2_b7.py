import pytest
from tqdm._tqdm import tqdm


def test_format_meter_desc_key_mutant_M55():
    with pytest.raises(KeyError):
        tqdm.format_meter(10, 100, 0.1, prefix='Test', ascii=False, unit='it', unit_scale=False, rate=None, bar_format='{XXdescXX}')

def test_format_meter_desc_key_mutant_M56():
    with pytest.raises(KeyError):
        tqdm.format_meter(10, 100, 0.1, prefix='Test', ascii=False, unit='it', unit_scale=False, rate=None, bar_format='{DESC}')





