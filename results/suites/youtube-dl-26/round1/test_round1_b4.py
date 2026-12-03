import re
import pytest
from youtube_dl.utils import js_to_json




@pytest.mark.parametrize('input_code, expected_output', [
    ('true', 'true'),
    ('false', 'false'),
    ('null', 'null')
], ids=['boolean_true', 'boolean_false', 'null'])
def test_boolean_and_null_values(input_code, expected_output):
    assert js_to_json(f"'{input_code}'") == f'"%s"' % input_code




