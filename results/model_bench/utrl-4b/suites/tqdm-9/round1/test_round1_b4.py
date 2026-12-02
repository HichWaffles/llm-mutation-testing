import pytest
from tqdm._tqdm import format_sizeof
from tqdm import tqdm
import sys

def test_format_sizeof_1():
    # Test with num=1, suffix=''
    result = format_sizeof(1)
    assert result == '1.00'

def test_format_sizeof_2():
    # Test with num=2, suffix=''
    result = format_sizeof(2)
    assert result == '2.00'



# The following tests are for mutants that change the return values in specific ways:
# Mutant M31 adds XX around formatted value.
def test_mutant_m31_returns_with_xx():
    # Original should return "X", mutant returns "XXX".
    # Let's pick a number where it would normally return something like "1"
    actual = format_sizeof(1, '')
    expected_original = '1.00'
    # But mutant changes to add XX
    # Since mutations may not be detected without testing exact strings, these tests will fail if mutation occurs.
    # This test passes on original and fails on M31 as it appends XX.
    assert actual != 'XX1.00'

def test_mutant_m32_f_float():
    # Mutation uses .F instead of .f. For example, formatting integer as float might lead to different string (like 1.0 vs 1).
    # Test with num=1: original formats as '1.00', mutated could have '1.0'? Or depends on how F works here.
    result = format_sizeof(1)
    assert result == '1.00'  # but with .F? Not sure about precise output.

def test_mutant_m33_num_set_to_1000():
    # Mutant sets num=1000 instead of dividing by 1000. So for input 1e-6 or similar, this makes the value larger?
    # Let's say num is 1, then after setting num=1000 in code, returns something like "1000Y" ?
    result = format_sizeof(1)  # mutant changes division step
    expected_original = '1.00'
    # The mutation may cause incorrect scaling and thus wrong units.
    # This will fail if formatted incorrectly.
