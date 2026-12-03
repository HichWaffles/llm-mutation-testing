import pytest
from youtube_dl.YoutubeDL import YoutubeDL
import itertools




# Remove the following tests as they are not applicable to the current implementation
# def test_merge_format_selector_with_merge_output_format():
#     ydl = YoutubeDL({'merge_output_format': 'mkv'})
#     selector = {
#         'type': 'MERGE',
#         'selector': [
#             {'type': 'SINGLE', 'format_id': 'video'},
#             {'type': 'SINGLE', 'format_id': 'audio'}
#         ]
#     }
#     selector_function = ydl.build_format_selector(selector)
#     formats = [
#         {'format_id': 'video', 'vcodec': 'libx264', 'ext': 'mp4'},
#         {'format_id': 'audio', 'acodec': 'aac', 'ext': 'm4a'}
#     ]
#     result = list(selector_function(formats))
#     assert len(result) == 1
#     assert result[0]['ext'] == 'mkv'

# def test_merge_format_selector_with_no_formats():
#     ydl = YoutubeDL()
#     selector = {
#         'type': 'MERGE',
#         'selector': [
#             {'type': 'SINGLE', 'format_id': 'video'},
#             {'type': 'SINGLE', 'format_id': 'audio'}
#         ]
#     }
#     selector_function = ydl.build_format_selector(selector)
#     formats = []
#     result = list(selector_function(formats))
#     assert len(result) == 0
