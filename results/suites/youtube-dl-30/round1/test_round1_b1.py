import pytest
from youtube_dl.YoutubeDL import YoutubeDL


def test_build_format_selector_missing_close_parenthesis():
    ydl = YoutubeDL()
    with pytest.raises(SyntaxError) as exc_info:
        ydl.build_format_selector('valid[(]')
    assert 'Missing closing/opening brackets' in str(exc_info.value)

    
def test_build_format_selector_parse_single_selection():
    ydl = YoutubeDL()
    selector = ydl.build_format_selector('mp4')
    formats = [{'ext': 'webm'}, {'ext': 'flv'}, {'ext': 'mp4'}]
    filtered_formats = list(selector(formats))
    assert len(filtered_formats) == 1 and filtered_formats[0]['ext'] == 'mp4'



# Additional tests can be added here if more edge cases are identified
