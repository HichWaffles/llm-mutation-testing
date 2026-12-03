import pytest
from tqdm._tqdm import tqdm, TqdmDeprecationWarning, TqdmKeyError
import sys
import time

def test_smoothing_none():
    t = tqdm(smoothing=None)
    assert t.smoothing == 0

def test_smoothing_not_none():
    t = tqdm(smoothing=1)
    assert t.smoothing == 1

def test_postfix_none():
    t = tqdm(postfix=None)
    assert t.postfix is None



def test_position_not_none():
    t = tqdm(position=1)
    assert t.pos == -1

















