import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL














def test_build_format_selector_merge_no_formats_with_filter_and_merge_output_format_lowercase_and_custom_and_merge_and_custom_and_merge():
    ydl = YoutubeDL({'merge_output_format': 'mp4'})
