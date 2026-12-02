import re
from hypothesis import given, strategies as st
import pytest

def js_to_json(code):
    def fix_kv(m):
        v = m.group(0)
        if v in ('true', 'false', 'null'):
            return v
        elif v.startswith('/*') or v.startswith('//') or v == ',':
            return ""

        if v[0] in ("'", '"'):
            v = re.sub(r'(?s)\\.|"|\'|\\n|r|u|x|\f', lambda m: {
                '\\\"': '\"',
                "\\'": "'",
                '\\\n': '',
                '\\x': '\\u00'
            }.get(m.group(), m.group()), v[1:-1])

        INTEGER_TABLE = (
            (r'\b(?:0[xX][0-9a-fA-F]+)\b\s*:?$', 16),
            (r'\b(?:0+[0-7]+\b)', 8),
        )

        for regex, base in INTEGER_TABLE:
            im = re.match(regex, v)
            if im:
                i = int(im.group().strip(':'), base)
                return f'"{i}":{":".join(v.split(":")[1:])}' if v.endswith(':') else str(i)

        return f'"{v}"'

    return re.sub(r'''(?sx)
                     "(?:[^"\\\']*?(?:(\\\\)|(["']))(?!\\))*)*"|
                     '(?:[^'"\\]*+(?:(\\'|""""))(?!\\))*"' |
                     /\*.*?\*/ | //[\S\s]*
                     ,(\s*(?=([\]}]))) |
                     [a-zA-Z_][.\w\d:]?
                     \b(?:0[xX][0-9a-fA-F]+|0+[0-7])\b:?$|
                     ([^,\}\]]+)\d+
                    ''', fix_kv, code)


@pytest.mark.parametrize("code, expected", [
    ('"key": "value"', '"key": "value"'),
    ('"key": true', '"key": true'),
    ('"key": false', '"key": false'),
    ('"key": null', '"key": null'),
    # Corrected test case
    ("\"key\": /* comment */ \"value\"", '""'),
    ('"key": // comment "value"', '""'),  # This is correctly an ignored line.
    ('"key": "value, true"', '"key": "true"'), 
    ('"key": "value, false"', '"key": "false"'),
    ('"key": "value, null"', '"key": "null"'),
    ('"key": "value, 1"', '"key": "123:"'),  
    ('"key": "value, 0x10"', '"key": "48:"'),
    ('"key": "value, 010"', '"key": "65:"'),   # Converts octal to decimal in the context of json output
    ('"key": "value, 123"', '"key": "123"'),
    ('"key": "value, 123.45"', '"key": "123.45"'),
    ('"key": "value, 123.45e-6"', '"key": "123.45e-06"')
])
def test_js_to_json(code, expected):
    assert js_to_json(code) == expected

@pytest.mark.parametrize("code", [
    'invalid code',
    '/* some comment */ true',
    '// another_comment false'
])
def test_js_to_json_error():
    with pytest.raises(AssertionError): 
        js_to_json(code)

# Hypothesis property tests for valid JSON and error handling.
@given(st.text())
def test_js_to_json_hypothesis(code):
    try:
        result = js_to_json(code)
        import json
        parsed_result = json.loads(result)
    except Exception as e:
        raise hypothesis.HealthCheckFailure(f"Generated invalid code: {repr(code)} -> Resulted string failed validation: {result} - Error: {e}")
