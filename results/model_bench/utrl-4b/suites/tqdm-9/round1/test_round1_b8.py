import pytest
from tqdm._tqdm import format_sizeof
from tqdm import tqdm
import sys


# Equivalence comments for mutants:
#
# M71: Replaced '+' with >> in string concatenation; this would cause incorrect operations on strings.
#      Since the original code uses + to concatenate strings and mutations use bitwise operators,
#      any test that expects correct string concatenation will fail here.
#
# M72: Same as above, but with << operator instead of +. The result is an invalid operation leading to wrong outputs.
#
