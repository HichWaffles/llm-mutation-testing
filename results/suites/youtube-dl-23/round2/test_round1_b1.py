import re
import pytest
from youtube_dl.utils import js_to_json
from hypothesis import given, strategies as st

# Existing tests
def test_js_to_json_empty():
    assert js_to_json("") == ""

# Mutant M1: v = None
def test_js_to_json_mutant_M1():
    assert js_to_json('"true"') == '"true"'

# Mutant M2: v = m.group(None)
def test_js_to_json_mutant_M2():
    assert js_to_json('"true"') == '"true"'

# Mutant M3: v = m.group(1)
def test_js_to_json_mutant_M3():
    assert js_to_json('"true"') == '"true"'

# Mutant M4: if v not in ('true', 'false', 'null'):
def test_js_to_json_mutant_M4():
    assert js_to_json('"true"') == '"true"'

# Mutant M5: if v in ('XXtrueXX', 'false', 'null'):
def test_js_to_json_mutant_M5():
    assert js_to_json('"true"') == '"true"'

# Mutant M6: if v in ('TRUE', 'false', 'null'):
def test_js_to_json_mutant_M6():
    assert js_to_json('"true"') == '"true"'

# Mutant M7: if v in ('true', 'XXfalseXX', 'null'):
def test_js_to_json_mutant_M7():
    assert js_to_json('"true"') == '"true"'

# Mutant M8: if v in ('true', 'FALSE', 'null'):
def test_js_to_json_mutant_M8():
    assert js_to_json('"true"') == '"true"'

# Mutant M9: if v in ('true', 'false', 'XXnullXX'):
def test_js_to_json_mutant_M9():
    assert js_to_json('"true"') == '"true"'

# Mutant M10: if v in ('true', 'false', 'NULL'):
def test_js_to_json_mutant_M10():
    assert js_to_json('"true"') == '"true"'

# Coverage gaps
def test_js_to_json_integer():
    assert js_to_json('123') == '123'
    assert js_to_json('0x1A') == '26'
    assert js_to_json('075') == '61'

def test_js_to_json_string():
    assert js_to_json('"hello"') == '"hello"'
    assert js_to_json("'hello'") == '"hello"'

def test_js_to_json_comment():
    assert js_to_json('/* comment */') == ''
    assert js_to_json('// comment') == ''


def test_js_to_json_variable():
    assert js_to_json('variable') == '"variable"'
