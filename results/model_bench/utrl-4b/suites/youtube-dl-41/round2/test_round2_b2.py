import re
from youtube_dl.utils import unified_strdate
import datetime
import email.utils





def test_unified_strdate_05_04_23_12_00_with_email_date():
    # Original code should parse "Wed, 05 Apr 2023 12:00:00" as 20230405
    assert unified_strdate("Wed, 05 Apr 2023 12:00:00") == "20230405"

