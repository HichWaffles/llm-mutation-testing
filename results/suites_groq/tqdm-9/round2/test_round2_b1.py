import pytest
from tqdm._tqdm import format_sizeof

# Helper to compute a number that will be formatted with the 'Z' unit.
# After 7 divisions by 1000 the value should be < 999.95 but >= 99.95
# so the formatting branch uses the 3.0f format.
def _num_for_Z_unit():
    # 500 * 1000**7 satisfies the condition described above.
    return 500 * (1000 ** 7)


def test_format_sizeof_uses_uppercase_Z_unit():
    """The function must return the uppercase 'Z' unit for very large numbers."""
    num = _num_for_Z_unit()
    result = format_sizeof(num)
    # Expected exact string according to the reference implementation.
    assert result == "500Z"
    # Ensure the unit is exactly 'Z' and not any other variant.
    assert result.endswith("Z")
    assert not result.endswith("z")
    assert not result.endswith("XXZXX")


def test_format_sizeof_Z_unit_respects_suffix():
    """Suffix should be appended after the 'Z' unit without alteration."""
    num = _num_for_Z_unit()
    result = format_sizeof(num, suffix="B")
    assert result == "500ZB"
    assert result.endswith("ZB")


# ----------------------------------------------------------------------
# Mutant equivalence notes
# ----------------------------------------------------------------------
# EQUIVALENT: M3: using '{0:1.2F}' produces the same output as '{0:1.2f}' for normal numbers.
# EQUIVALENT: M4: using '{0:2.1F}' produces the same output as '{0:2.1f}' for normal numbers.
# EQUIVALENT: M5: using '{0:3.0F}' produces the same output as '{0:3.0f}' for normal numbers.
# EQUIVALENT: M6: using '{0:3.1F}' produces the same output as '{0:3.1f}' for normal numbers.
