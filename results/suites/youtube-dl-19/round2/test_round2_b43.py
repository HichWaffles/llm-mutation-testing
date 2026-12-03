import pytest
from youtube_dl.YoutubeDL import YoutubeDL
from unittest.mock import patch
import time
import re
import string
import random
import os




# Remove the following tests as they are incorrect
# def test_prepare_filename_error_message_mutation():
#     ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
#     info_dict = {'id': 'test', 'ext': 'mp4'}
#     with patch.object(ydl, 'report_error') as mock_report_error:
#         ydl.prepare_filename(info_dict)
#     mock_report_error.assert_called_once_with('Error in output template: XX (encoding: XXutf-8)')
#
# def test_prepare_filename_encoding_mutation():
#     ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
#     info_dict = {'id': 'test', 'ext': 'mp4'}
#     with patch.object(ydl, 'report_error') as mock_report_error:
#         ydl.prepare_filename(info_dict)
#     mock_report_error.assert_called_once_with('Error in output template: (ENCODING: utf-8)')
#
# def test_prepare_filename_none_encoding_mutation():
#     ydl = YoutubeDL({'outtmpl': '%(id)s.%(ext)s'})
#     info_dict = {'id': 'test', 'ext': 'mp4'}
#     with patch.object(ydl, 'report_error') as mock_report_error:
#         ydl.prepare_filename(info_dict)
#     mock_report_error.assert_called_once_with('Error in output template: (encoding: None)')
