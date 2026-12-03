import re
import pytest
from youtube_dl.utils import js_to_json


def test_js_to_json_empty():
    assert js_to_json("") == ""






# Hypothesis property tests
from hypothesis import given, strategies as st

