import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_parse_format_selection_comma_outside_group_or_choice_mutant_M351():
    ydl = YoutubeDL()
    format_spec = "best < (bestaudio/bestvideo)"
    with pytest.raises(SyntaxError):
        ydl.build_format_selector(format_spec)


def test_parse_format_selection_comma_outside_group_or_choice_mutant_M353():
    ydl = YoutubeDL()
    format_spec = "best [ (bestaudio/bestvideo)"
    with pytest.raises(SyntaxError):
        ydl.build_format_selector(format_spec)

def test_parse_format_selection_comma_outside_group_or_choice_mutant_M354():
    ydl = YoutubeDL()
    format_spec = "best (bestaudio/bestvideo)"
    with pytest.raises(SyntaxError):
        ydl.build_format_selector(format_spec)



def test_parse_format_selection_comma_outside_group_or_choice_mutant_M357():
    ydl = YoutubeDL()
    format_spec = "best (bestaudio/bestvideo"
    with pytest.raises(SyntaxError):
        ydl.build_format_selector(format_spec)

def test_parse_format_selection_comma_outside_group_or_choice_mutant_M358():
    ydl = YoutubeDL()
    format_spec = "best (bestaudio/bestvideo)"
    with pytest.raises(SyntaxError):
        ydl.build_format_selector(format_spec)


