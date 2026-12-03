import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError



def test_valid_initialization():
    t = tqdm(total=5, desc="Test", disable=False)
    assert not t.disable
    assert t.total == 5
    assert t.desc == "Test"
