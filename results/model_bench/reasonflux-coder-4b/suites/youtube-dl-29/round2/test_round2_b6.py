import pytest
import re
import datetime
import email
import youtube_dl

def test_unified_strdate_m51():
    assert youtube_dl.utils.unified_strdate('2023-10-05T14:30') == '20231005'

def test_unified_strdate_m52():
    assert youtube_dl.utils.unified_strdate('2023-10-05T14:30') == '20231005'

def test_unified_strdate_m53():
    assert youtube_dl.utils.unified_strdate('2023-10-05T14:30') == '20231005'




def test_unified_strdate_m57():
    assert youtube_dl.utils.unified_strdate('2023/10/05') == '20231005'

def test_unified_strdate_m58():
    assert youtube_dl.utils.unified_strdate('2023/10/05') == '20231005'

def test_unified_strdate_m59():
    assert youtube_dl.utils.unified_strdate('2023/10/05') == '20231005'

def test_unified_strdate_m60():
    assert youtube_dl.utils.unified_strdate('2023/10/05') == '20231005'
