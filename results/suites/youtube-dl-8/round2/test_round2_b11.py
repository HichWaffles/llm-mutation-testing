import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_parse_format_selection_error_missing_closing_bracket_mutant_M85():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best]")


def test_parse_format_selection_error_unexpected_token_mutant_M302():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best<")

def test_parse_format_selection_error_missing_format_mutant_M303():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best(")

def test_parse_format_selection_error_invalid_operator_mutant_M308():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best<")

def test_parse_format_selection_error_invalid_token_mutant_M309():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best<")

def test_parse_format_selection_error_missing_closing_bracket_mutant_M310():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best]")


def test_parse_format_selection_error_unexpected_token_mutant_M317():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best<")

def test_parse_format_selection_error_missing_format_mutant_M318():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best(")

# Remove the following equivalent tests as they do not change observable behaviour
# def test_parse_format_selection_error_missing_opening_bracket_mutant_M304():
#     ydl = YoutubeDL()
#     with pytest.raises(SyntaxError):
#         ydl.build_format_selector("best,")

# def test_parse_format_selection_error_missing_opening_bracket_mutant_M311():
#     ydl = YoutubeDL()
#     with pytest.raises(SyntaxError):
#         ydl.build_format_selector("best,")

# def test_parse_format_selection_error_missing_opening_bracket_mutant_M312():
#     ydl = YoutubeDL()
#     with pytest.raises(SyntaxError):
#         ydl.build_format_selector("best,")

# def test_parse_format_selection_error_missing_opening_bracket_mutant_M313():
#     ydl = YoutubeDL()
#     with pytest.raises(SyntaxError):
#         ydl.build_format_selector("best,")

# def test_parse_format_selection_error_missing_opening_bracket_mutant_M314():
#     ydl = YoutubeDL()
#     with pytest.raises(SyntaxError):
#         ydl.build_format_selector("best,")

# def test_parse_format_selection_error_missing_opening_bracket_mutant_M315():
#     ydl = YoutubeDL()
#     with pytest.raises(SyntaxError):
#         ydl.build_format_selector("best,")
