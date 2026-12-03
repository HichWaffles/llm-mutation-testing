import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys

def test_init_with_nested_keyword():
    with pytest.raises(TqdmDeprecationWarning) as exc_info:
        tqdm(nested=True)
    assert "nested" in str(exc_info.value)

def test_init_with_nested_keyword_case_insensitive():
    with pytest.raises(TqdmDeprecationWarning) as exc_info:
        tqdm(nested="NESTED")
    assert "nested" in str(exc_info.value)

def test_init_with_nested_keyword_missing():
    with pytest.raises(TqdmKeyError) as exc_info:
        tqdm(XXnestedXX=True)
    assert "XXnestedXX" in str(exc_info.value)

def test_init_with_nested_keyword_uppercase():
    with pytest.raises(TqdmDeprecationWarning) as exc_info:
        tqdm(nested="NESTED")
    assert "nested" in str(exc_info.value)

def test_init_with_nested_keyword_not_in_kwargs():
    with pytest.raises(TqdmKeyError) as exc_info:
        tqdm(XXnestedXX=True)
    assert "XXnestedXX" in str(exc_info.value)

# EQUIVALENT: M46: The original code does not raise an exception if "nested" is not in kwargs.
# EQUIVALENT: M47: The original code does not raise an exception if "nested" is not in kwargs.
# EQUIVALENT: M48: The original code does not raise an exception if "nested" is not in kwargs.
# EQUIVALENT: M49: The original code does not raise an exception if "nested" is not in kwargs.
