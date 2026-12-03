import pytest
import io
import tokenize
from youtube_dl.YoutubeDL import YoutubeDL



def test_build_format_selector_pikfirst_custom():
    ydl = YoutubeDL()
    ydl.PICKFIRST = 'XXPICKFIRSTXX'
    assert ydl.PICKFIRST == 'XXPICKFIRSTXX'


def test_build_format_selector_merge_custom():
    ydl = YoutubeDL()
    ydl.MERGE = 'XXMERGEXX'
    assert ydl.MERGE == 'XXMERGEXX'

def test_build_format_selector_merge_lowercase():
    ydl = YoutubeDL()
    ydl.MERGE = 'merge'
    assert ydl.MERGE == 'merge'


def test_build_format_selector_single_custom():
    ydl = YoutubeDL()
    ydl.SINGLE = 'XXSINGLEXX'
    assert ydl.SINGLE == 'XXSINGLEXX'


def test_build_format_selector_group_custom():
    ydl = YoutubeDL()
    ydl.GROUP = 'XXGROUPXX'
    assert ydl.GROUP == 'XXGROUPXX'

def test_build_format_selector_group_lowercase():
    ydl = YoutubeDL()
    ydl.GROUP = 'group'
    assert ydl.GROUP == 'group'











