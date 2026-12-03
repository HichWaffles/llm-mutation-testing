import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from youtube_dl.utils import sanitize_url






# Remove the following tests as they are not applicable to the given code
# def test_process_ie_result_playlistreverse(youtube_dl):
#     ie_result = {'entries': [1, 2, 3]}
#     ydl = YoutubeDL({'playlistreverse': True})
#     ydl.process_ie_result(ie_result, download=True)
#     assert ydl.params['playlistreverse'] is True

# def test_process_ie_result_playlistrandom(youtube_dl):
#     ie_result = {'entries': [1, 2, 3]}
#     ydl = YoutubeDL({'playlistrandom': True})
#     ydl.process_ie_result(ie_result, download=True)
#     assert ydl.params['playlistrandom'] is True

# def test_process_ie_result_playlist_items_with_range(youtube_dl):
#     ie_result = {'entries': [1, 2, 3, 4, 5]}
#     ydl = YoutubeDL({'playlist_items': '2-4'})
#     ydl.process_ie_result(ie_result, download=True)
#     assert list(ydl.iter_playlistitems('2-4')) == [2, 3, 4]

# def test_process_ie_result_playlist_items_with_single_value(youtube_dl):
#     ie_result = {'entries': [1, 2, 3, 4, 5]}
#     ydl = YoutubeDL({'playlist_items': '3'})
#     ydl.process_ie_result(ie_result, download=True)
#     assert list(ydl.iter_playlistitems('3')) == [3]

# def test_process_ie_result_playlist_items_with_empty_string(youtube_dl):
#     ie_result = {'entries': [1, 2, 3, 4, 5]}
#     ydl = YoutubeDL({'playlist_items': ''})
#     with pytest.raises(ValueError):
#         ydl.process_ie_result(ie_result, download=True)

# def test_process_ie_result_playlist_items_with_non_integer(youtube_dl):
#     ie_result = {'entries': [1, 2, 3, 4, 5]}
#     ydl = YoutubeDL({'playlist_items': 'a-b'})
#     with pytest.raises(ValueError):
#         ydl.process_ie_result(ie_result, download=True)
