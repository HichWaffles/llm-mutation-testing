import re
import pytest
from hypothesis import given, strategies as st

# Import the function under test
from youtube_dl.utils import get_elements_by_attribute, unescapeHTML


# Helper to build a simple tag with optional attribute quoting
def make_tag(tag_name, attr_name, attr_value, content, quote_attr=True):
    if quote_attr:
        attr = f'{attr_name}="{attr_value}"'
    else:
        attr = f'{attr_name}={attr_value}'
    return f'<{tag_name} {attr}>{content}</{tag_name}>'


def test_basic_extraction():
    html = '<div id="myid">Hello World</div>'
    assert get_elements_by_attribute('id', 'myid', html) == ['Hello World']


def test_single_quotes_attribute():
    html = "<span class='highlight'>Text</span>"
    assert get_elements_by_attribute('class', 'highlight', html) == ['Text']


def test_attribute_without_quotes():
    html = "<p data-value=123>Number</p>"
    # The regex allows unquoted values
    assert get_elements_by_attribute('data-value', '123', html) == ['Number']


def test_multiple_matches():
    html = (
        '<a href="link1">One</a>'
        '<a href="link2">Two</a>'
        '<a href="link1">Three</a>'
    )
    # Only tags with href="link1" should be returned, preserving order
    assert get_elements_by_attribute('href', 'link1', html) == ['One', 'Three']


def test_no_match_returns_empty():
    html = '<div class="present">Content</div>'
    assert get_elements_by_attribute('id', 'missing', html) == []


def test_content_starting_with_quotes_is_stripped():
    html = '<title data="val">"Quoted Content"</title>'
    # The outer double quotes should be stripped
    assert get_elements_by_attribute('data', 'val', html) == ['Quoted Content']

    html2 = "<title data='val'>'Single quoted'</title>"
    assert get_elements_by_attribute('data', 'val', html2) == ['Single quoted']


def test_unescape_html_entities():
    html = '<p data="x">Hello &amp; Goodbye &lt;test&gt;</p>'
    # unescapeHTML should convert &amp; -> &, &lt; -> <, &gt; -> >
    assert get_elements_by_attribute('data', 'x', html) == ['Hello & Goodbye <test>']


def test_escape_value_true_escapes_regex_meta_characters():
    # The value contains regex meta characters that should be escaped
    html = '<div data="a+b*c?">Meta</div>'
    # With escape_value=True (default) the '+' etc are escaped, so match succeeds
    assert get_elements_by_attribute('data', 'a+b*c?', html) == ['Meta']

    # If we turn off escaping, the pattern becomes a regex and will not match literally
    assert get_elements_by_attribute('data', 'a+b*c?', html, escape_value=False) == []


def test_attribute_name_with_special_allowed_chars():
    html = '<custom:tag my-attr_="val">Special</custom:tag>'
    assert get_elements_by_attribute('my-attr_', 'val', html) == ['Special']


def test_content_with_inner_tags_is_captured_greedily():
    html = '<div id="outer"><p>Inner</p></div>'
    # The regex is non-greedy for content, but should capture everything up to the closing </div>
    assert get_elements_by_attribute('id', 'outer', html) == ['<p>Inner</p>']


def test_attribute_value_containing_quotes_is_handled_when_escaped():
    # The attribute value itself contains a double quote; it is HTML‑escaped in the source.
    html = '<span title="He said &quot;Hi&quot;">Greeting</span>'

    # Passing the raw value with literal quotes does NOT match (function does not decode entities)
    assert get_elements_by_attribute('title', 'He said "Hi"', html) == []

    # Passing the HTML‑escaped value matches correctly
    assert get_elements_by_attribute('title', 'He said &quot;Hi&quot;', html) == ['Greeting']


@given(
    attr=st.text(min_size=1, max_size=5, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd'))),
    val=st.text(min_size=1, max_size=5, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd'))),
    cont=st.text(min_size=0, max_size=10, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd', 'Zs'))),
)
def test_hypothesis_round_trip(attr, val, cont):
    """
    For simple alphanumeric attribute names, values and content without special characters,
    get_elements_by_attribute should return exactly the content we placed inside the tag.
    """
    html = make_tag('test', attr, val, cont, quote_attr=True)
    result = get_elements_by_attribute(attr, val, html)
    # The function always returns a list; we expect a single element equal to cont
    assert result == [cont]


@given(
    attr=st.text(min_size=1, max_size=5, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd'))),
    val=st.text(min_size=1, max_size=5, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd'))),
    cont=st.text(min_size=0, max_size=10, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd', 'Zs'))),
)
def test_hypothesis_escape_false_behaviour(attr, val, cont):
    """
    When escape_value=False, the raw value is used as a regex pattern.
    For alphanumeric values this behaves the same as the escaped version.
    """
    html = make_tag('test', attr, val, cont, quote_attr=True)
    escaped = get_elements_by_attribute(attr, val, html, escape_value=True)
    raw = get_elements_by_attribute(attr, val, html, escape_value=False)
    assert escaped == raw == [cont]
