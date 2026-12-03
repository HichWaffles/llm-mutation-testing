import re
from youtube_dl.utils import get_elements_by_attribute, unescapeHTML

def test_get_elements_by_attribute_normal():
    html = '<div id="test">Content1</div><div id="test">Content2</div>'
    assert get_elements_by_attribute('id', 'test', html) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_escape():
    html = '<div id="test">Content1</div><div id="test">Content2</div>'
    assert get_elements_by_attribute('id', 'test', html, escape_value=False) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_quotes():
    html = '<div id="test">Content1</div><div id=\'test\'>Content2</div>'
    assert get_elements_by_attribute('id', 'test', html) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_single_quote():
    html = '<div id=\'test\'>Content1</div><div id="test">Content2</div>'
    assert get_elements_by_attribute('id', 'test', html) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes():
    html = '<div id=test>Content1</div><div id=test>Content2</div>'
    assert get_elements_by_attribute('id', 'test', html) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_no_escape():
    html = '<div id=test>Content1</div><div id=test>Content2</div>'
    assert get_elements_by_attribute('id', 'test', html, escape_value=False) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_single_quote():
    html = '<div id=\'test\'>Content1</div><div id=test>Content2</div>'
    assert get_elements_by_attribute('id', 'test', html) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_single_quote_no_escape():
    html = '<div id=\'test\'>Content1</div><div id=test>Content2</div>'
    assert get_elements_by_attribute('id', 'test', html, escape_value=False) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_double_quote():
    html = '<div id="test">Content1</div><div id=test>Content2</div>'
    assert get_elements_by_attribute('id', 'test', html) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_double_quote_no_escape():
    html = '<div id="test">Content1</div><div id=test>Content2</div>'
    assert get_elements_by_attribute('id', 'test', html, escape_value=False) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_double_quote_single_quote():
    html = '<div id=\'test\'>Content1</div><div id="test">Content2</div>'
    assert get_elements_by_attribute('id', 'test', html) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_double_quote_single_quote_no_escape():
    html = '<div id=\'test\'>Content1</div><div id="test">Content2</div>'
    assert get_elements_by_attribute('id', 'test', html, escape_value=False) == ['Content1', 'Content2']

def test_get_elements_by_attribute_normal_no_quotes_double_quote_single_quote_double_quote():
    html = '<div id="test">Content1</div><div id=\'test\'>Content2</div>'
