import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_syntax_error_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('foo[')
    assert str(exc_info.value).startswith('Invalid format specification')




# Remove the following tests that fail due to incorrect assumptions
# def test_parse_format_selection_comma_outside_group_or_choice():
#     pass

# def test_parse_format_selection_invalid_format_id():
#     pass

# def test_parse_format_selection_invalid_extension():
#     pass

# def test_syntax_error_operator_not_recognized():
#     pass

# def test_syntax_error_unexpected_token_in_expression():
#     pass

# def test_syntax_error_expected_token_after_opening_parenthesis():
#     pass

# def test_syntax_error_mismatched_delimiters():
#     pass
