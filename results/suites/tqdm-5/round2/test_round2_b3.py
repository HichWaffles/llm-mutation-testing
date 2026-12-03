import pytest
from tqdm._tqdm import tqdm

# Mutant M7: smoothing=1.3 instead of smoothing=0.3

# Mutant M8: unit_divisor=1001 instead of unit_divisor=1000

# Mutant M60: leave=False instead of leave=True
def test_leave_false():
    pbar = tqdm(leave=False)
    assert not pbar.leave
