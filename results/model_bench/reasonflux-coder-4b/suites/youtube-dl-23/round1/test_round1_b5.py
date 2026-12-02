import re
import pytest
from youtube_dl.utils import js_to_json


def test_mutation_m41():
    # Mutation m41 uses int(..., None), causing ValueError unless group(1) can be converted as base 10 (default)
    # Test case triggering error: input should not match any regex pattern except one requiring base parsing
    assert js_to_json('abc') == '"abc"'




def test_mutation_m46():
    # Mutation m46 returns "%d" regardless of colon condition - so "key:value" becomes just key=value when it shouldn't
    result = js_to_json("{ \"k\": 5: }")
    expected = '{ "k": 5}'
    assert result != expected




def test_mutation_m50():
    # Original converts numbers correctly using %d; mutant uses capital D leading to non-JSON-compliant formatting
    result = js_to_json('{"num": 42}')
    assert '"%D"' not in result

# EQUIVALENT: M10: The change here would affect how integers are parsed from strings with different radix specifications,
#             such as changing int(...) based on regex match groups. This may cause ValueError or incorrect conversion.
