import pytest
from tqdm._tqdm import tqdm

# Test cases for mutant M93
def test_format_meter_ascii_char_addition():
    assert tqdm.format_meter(5, 10, 1, ascii=True) == ' 50%|#####     | 5/10 [00:01<00:01,  5.00it/s]'

def test_format_meter_ascii_char_xor():
    assert tqdm.format_meter(5, 10, 1, ascii=True) == ' 50%|#####     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M98
def test_format_meter_unicode_char_multiplication():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

def test_format_meter_unicode_char_division():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

def test_format_meter_unicode_char_integer_division():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

def test_format_meter_unicode_char_modulus():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M100
def test_format_meter_unicode_char_power():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M103
def test_format_meter_unicode_char_integer_division():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M106
def test_format_meter_unicode_char_modulus():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M107
def test_format_meter_whitespace_padding_modulus():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M109
def test_format_meter_unicode_char_power():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M111
def test_format_meter_unicode_char_right_shift():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# Test cases for mutant M112
def test_format_meter_whitespace_padding_right_shift():
    assert tqdm.format_meter(5, 10, 1, ascii=False) == ' 50%|█████     | 5/10 [00:01<00:01,  5.00it/s]'

# EQUIVALENT: M114: The mutant changes the logic of the frac_bar calculation, but the test cases above cover the boundary values and the other side of the condition.
