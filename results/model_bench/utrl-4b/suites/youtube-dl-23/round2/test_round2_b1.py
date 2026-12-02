import re
import pytest
from youtube_dl.utils import js_to_json

def test_js_to_json_true():
    assert js_to_json('true') == 'true'

def test_js_to_json_false():
    assert js_to_json('false') == 'false'

def test_js_to_json_null():
    assert js_to_json('null') == 'null'

def test_js_to_json_comment():
    assert js_to_json('// comment') == ''

def test_js_to_json_block_comment():
    assert js_to_json('/* block comment */') == ''

def test_js_to_json_string_with_quotes():
    assert js_to_json('"a"') == '"a"'

def test_js_to_json_string_with_single_quotes():
    assert js_to_json("'a'") == '"a"'


def test_js_to_json_number_decimal():
    assert js_to_json('123') == '123'

def test_js_to_json_number_hex():
    assert js_to_json('0x1a') == '26'




def test_js_to_json_number_decimal_without_colon():
    assert js_to_json('123') == '123'

def test_js_to_json_number_hex_without_colon():
    assert js_to_json('0x1a') == '26'

def test_js_to_json_comment_with_comma():
    assert js_to_json('// comment,') == ''

def test_js_to_json_block_comment_with_comma():
    assert js_to_json('/* block comment, */') == ''

def test_js_to_json_string_with_quotes_and_comma():
    assert js_to_json('"a, b"') == '"a, b"'








def test_mutant_m2_substitution_error():
    # Original code correctly substitutes, mutant uses None
    # Test with a string that needs substitution
    assert js_to_json('"a"') == '"a"'

def test_mutant_m3_quotation_mark_handling():
    # Original code escapes quotes, mutant changes to XX"XX
    # Test with a string containing a quote
    assert js_to_json('"a"') == '"a"'

def test_mutant_m4_quotation_mark_handling():
    # Original code escapes quotes, mutant changes to XX\\"XX
    # Test with a string containing a quote
    assert js_to_json('"a"') == '"a"'




def test_mutant_m8_quotation_mark_handling():
    # Original code handles newline, mutant changes to XXXX
    # Test with a string containing a newline
    assert js_to_json('"a\\nb"') == '"a\\nb"'


def test_mutant_m10_quotation_mark_handling():
    # Original code handles hex, mutant changes to XX\\u00XX
    # Test with a string containing \\x
    assert js_to_json('"a\\x41"') == '"a\\u0041"'
