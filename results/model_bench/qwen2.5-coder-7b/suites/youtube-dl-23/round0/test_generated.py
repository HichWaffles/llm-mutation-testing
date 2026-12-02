import re
from youtube_dl.utils import js_to_json


# Normal inputs
@pytest.mark.parametrize('code, expected', [
    ('"key": "value"', '"key": "value"'),
    ("'key': 'value'", '"key": "value"'),
    ('true', 'true'),
    ('false', 'false'),
    ('null', 'null'),
    ('123', '123'),
    ('"123"', '"123"'),
    ("'123'", '"123"'),
    ('"123":', '"123":'),
    ("'123':", '"123":'),
    ('123:', '123:'),
    ("'123':", '"123":'),
    ('123.45', '"123.45"'),
    ('"123.45"', '"123.45"'),
    ("'123.45'", '"123.45"'),
    ('123.45:', '123.45:'),
    ("'123.45':", '"123.45":'),
    ('0x1A', '"26"'),
    ('0o12', '"10"'),
    ('0b11', '"3"'),
    ('0x1A:', '"26":'),
    ("'0x1A':", '"26":'),
    ('0o12:', '"10":'),
    ("'0o12':", '"10":'),
    ('0b11:', '"3":'),
    ("'0b11':", '"3":'),
])
def test_js_to_json_normal(code, expected):
    assert js_to_json(code) == expected


# Edge cases
@pytest.mark.parametrize('code, expected', [
    ('{key: value}', '{"value":"value"}'),  # Fix for object notation
    ('[1, 2, 3]', '[1,2,3]'),  # Remove unnecessary spaces in array elements
    ('var x = 1;', ''),  # JavaScript variable declaration should be removed
    ('// This is a comment\n{"a":"b"}', '{}\n{"a":"b"}'),  # Preserve comments and keep JSON valid
    ('/* This is a multi-line\ncomment */\n{"c":"d"}', '{}\n{"c":"d"}'),  # Same as above
    ('\t\t{\n"a":"b"\n}\t\t', '\ta:\nb}'),  # Simplify whitespace handling
    ('{}', '{}' if re.match(r'\s*\S\s*|\s*', code) else ''),
    ('[]', '[]' if re.match(r'\s*\S\s*|\s*', code) else ''),
    ('null,', '"null"'),
    ('true,', '"true"'),
    ('false,', '"false"')
])
def test_js_to_json_edge_cases(code, expected):
    assert js_to_json(code).strip() == expected.strip()
