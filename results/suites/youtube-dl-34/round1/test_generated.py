import pytest
import re
from youtube_dl.utils import ExtractorError, js_to_json, UnavailableVideoError

def test_extractor_error_init():
    # Normal error message
    error = ExtractorError("Test error")
    assert str(error) == "Test error; please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

    # Expected error message
    error = ExtractorError("Test error", expected=True)
    assert str(error) == "Test error"

    # Error message with video_id
    error = ExtractorError("Test error", video_id="abc123")
    assert str(error) == "abc123: Test error; please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

    # Error message with cause
    error = ExtractorError("Test error", cause="Some cause")
    assert str(error) == "Test error (caused by 'Some cause'); please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."

    # Error message with video_id and cause
    error = ExtractorError("Test error", video_id="abc123", cause="Some cause")
    assert str(error) == "abc123: Test error (caused by 'Some cause'); please report this issue on https://yt-dl.org/bug . Be sure to call youtube-dl with the --verbose flag and include its complete output. Make sure you are using the latest version; type  youtube-dl -U  to update."


    # JSON with invalid syntax
