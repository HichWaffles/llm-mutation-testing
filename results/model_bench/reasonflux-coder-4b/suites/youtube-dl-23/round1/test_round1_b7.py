import re
import pytest
from youtube_dl.utils import js_to_json


def test_number_without_colon():
    assert js_to_json("123") == "123"


def test_number_with_colon():
    assert js_to_json("123:") == '"123":'
























