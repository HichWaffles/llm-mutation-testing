import pytest
from tqdm._tqdm import tqdm






def test_mininterval_large():
    """Test that mininterval can be a large positive number."""
    tqdm(mininterval=1000.0)

def test_maxinterval_large():
    """Test that maxinterval can be a large positive number."""
    tqdm(maxinterval=1000.0)


