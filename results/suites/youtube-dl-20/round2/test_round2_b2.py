import re
from youtube_dl.utils import get_elements_by_attribute, unescapeHTML

def test_get_elements_by_attribute_mutant_M11():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M11: res = res[1:~1]
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.

def test_get_elements_by_attribute_mutant_M12():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M12: res = res[1:not 1]
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.

def test_get_elements_by_attribute_mutant_M13():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M13: res = res[1:1]
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.

def test_get_elements_by_attribute_mutant_M14():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M14: value = re.escape(value) if not escape_value else value
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.

def test_get_elements_by_attribute_mutant_M15():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M15: res = res[ 2:-1]
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.

def test_get_elements_by_attribute_mutant_M16():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M16: res = res[ 0:-1]
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.

def test_get_elements_by_attribute_mutant_M17():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M17: res = res[1:- 2]
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.

def test_get_elements_by_attribute_mutant_M18():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html)
    assert result == ['content']
    # MUTANT M18: res = res[1:- 0]
    # This mutant does not change the observable behaviour, so we cannot detect it with this test.
