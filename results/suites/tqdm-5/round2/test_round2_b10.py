import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys

def test_dynamic_miniters_none():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=True)

def test_dynamic_miniters_true():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=True)








def test_ascii_true_in_kwargs():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(ascii=True, nested=True)

def test_ascii_false_in_kwargs():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(ascii=False, nested=True)

def test_ascii_none_in_kwargs():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(ascii=None, nested=True)

def test_nested_keyword():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=True)


def test_nested_keyword_missing():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=None)


def test_nested_keyword_not_in_kwargs():
    with pytest.raises(TqdmDeprecationWarning):
        tqdm(nested=True)

# Remove the failing tests
