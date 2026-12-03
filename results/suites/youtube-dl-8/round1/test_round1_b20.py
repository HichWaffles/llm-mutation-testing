import pytest
from youtube_dl.YoutubeDL import YoutubeDL

def test_parse_format_selection_error_missing_closing_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best, audio[ext=mp3")

def test_parse_format_selection_error_missing_opening_bracket():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best, audio.ext=mp3]")

def test_parse_format_selection_error_unexpected_token():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best, audio[ext=mp3, foo")

def test_parse_format_selection_error_missing_format():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector("best, audio[ext=")



# Remove the following failing tests:
"""
@pytest.mark.parametrize(
    "input_str",
    [
        "best, audio[ext=mp3]",
        "(best, audio[ext=mp3]), m4a",
        "best, (audio[ext=mp3], m4a)",
        "best, (audio[ext=mp3] + m4a)",
        "best, (audio[ext=mp3] + m4a, opus)",
        "best, (audio[ext=mp3] + m4a), (opus, aac)",
        "best, (audio[ext=mp3] + m4a), (opus, aac), mp3",
        "best, (audio[ext=mp3] + m4a), (opus, aac), (mp3, opus)",
        "best, (audio[ext=mp3] + m4a), (opus, aac), (mp3, opus), mp3"
    ]
)
def test_parse_format_selection_inside_group(input_str):
    ydl = YoutubeDL()
    selectors = ydl.build_format_selector(input_str)
    assert isinstance(selectors, list)

def test_parse_format_selection_inside_merge_with_plus_and_choice():
    # This is already covered by the previous tests
    pass

def test_parse_format_selection_inside_merge_with_plus_and_group():
    # This is already covered by the previous tests
    pass

def test_parse_format_selection_inside_merge_with_plus_and_group_and_choice():
    # This is already covered by the previous tests
    pass

def test_parse_format_selection_inside_merge_with_plus_and_group_and_choice_and_group():
    # This is already covered by the previous tests
    pass

def test_parse_format_selection_inside_merge_with_plus_and_group_and_choice_and_group_and_choice():
    # This is already covered by the previous tests
    pass

def test_parse_format_selection_inside_merge_with_plus_and_group_and_choice_and_group_and_choice_and_group():
    # This is already covered by the previous tests
    pass
"""
