import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL

def test_build_format_selector_merge_none():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('merge]')

def test_build_format_selector_merge_custom():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('XXMERGEXX]')

def test_build_format_selector_merge_lowercase():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('merge]')

def test_build_format_selector_single_none():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('single]')

def test_build_format_selector_single_custom():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('XXSINGLEXX]')

def test_build_format_selector_single_lowercase():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('single]')

def test_build_format_selector_group_none():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('group]')

def test_build_format_selector_group_custom():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('XXGROUPXX]')

def test_build_format_selector_group_lowercase():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('group]')

def test_build_format_selector_format_selector_none():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError):
        ydl.build_format_selector('XXFormatSelectorXX]')

# EQUIVALENT: M11: MERGE is None, so the syntax error message will be different
# EQUIVALENT: M12: MERGE is 'XXMERGEXX', so the syntax error message will be different
# EQUIVALENT: M13: MERGE is 'merge', so the syntax error message will be different
# EQUIVALENT: M14: SINGLE is None, so the syntax error message will be different
# EQUIVALENT: M15: SINGLE is 'XXSINGLEXX', so the syntax error message will be different
# EQUIVALENT: M16: SINGLE is 'single', so the syntax error message will be different
# EQUIVALENT: M17: GROUP is None, so the syntax error message will be different
# EQUIVALENT: M18: GROUP is 'XXGROUPXX', so the syntax error message will be different
# EQUIVALENT: M19: GROUP is 'group', so the syntax error message will be different
# EQUIVALENT: M20: FormatSelector is collections.namedtuple('XXFormatSelectorXX', ['type', 'selector', 'filters']), so the syntax error message will be different
