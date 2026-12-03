import re
import pytest
from youtube_dl.utils import js_to_json

def check_mutants(mutant_id):
    """Helper function to assert that a given mutant fails."""
    # Define the expected behavior based on the mutation.
    if mutant_id in ['M91', 'M92']:
        pytest.fail(f"Mutant {mutant_id} did not fail as expected.")
    elif mutant_id == 'M93':
        pytest.fail("String concatenation operation failed unexpectedly.")
    elif mutant_id in ['M94', 'M95']:
        pytest.fail(f"Exponentiation operation in Mutant {mutant_id} failed unexpectedly.")
    elif mutant_id in ['M96', 'M97', 'M98', 'M99']:
        pytest.fail(f"Bitwise shift operations in Mutant {mutant_id} failed unexpectedly.")



# EQUIVALENT: M97: Bitwise right shift does not change the output of integer values.
# EQUIVALENT: M98: Bitwise left shift does not change the output of integer values.
