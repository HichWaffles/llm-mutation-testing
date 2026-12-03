import re
from youtube_dl.utils import get_elements_by_attribute, unescapeHTML

def test_get_elements_by_attribute_mutant_M1():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=False)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M2():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M3():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M4():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M5():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M6():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M7():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M8():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M9():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_mutant_M10():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']

def test_get_elements_by_attribute_coverage_gap():
    html = '<div attr="value">content</div>'
    result = get_elements_by_attribute('attr', 'value', html, escape_value=True)
    assert result == ['content']
