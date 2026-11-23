import itertools
import re
import xml.etree.ElementTree as ET

import pytest
from hypothesis import given, strategies as st

# Import the functions under test
from youtube_dl.utils import (
    parse_dfxp_time_expr,
    dfxp2srt,
    srt_subtitles_timecode,
)


# ----------------------------------------------------------------------
# parse_dfxp_time_expr tests
# ----------------------------------------------------------------------
def test_parse_dfxp_time_expr_empty_returns_none():
    assert parse_dfxp_time_expr("") is None
    assert parse_dfxp_time_expr(None) is None


@pytest.mark.parametrize(
    "expr,expected",
    [
        ("0", 0.0),
        ("12", 12.0),
        ("3.5", 3.5),
        ("7s", 7.0),
        ("2.25s", 2.25),
        ("00s", 0.0),
        ("0.0s", 0.0),
    ],
)
def test_parse_dfxp_time_expr_seconds(expr, expected):
    assert parse_dfxp_time_expr(expr) == expected


@pytest.mark.parametrize(
    "expr,expected",
    [
        ("0:00:00", 0.0),
        ("0:00:01", 1.0),
        ("0:01:00", 60.0),
        ("1:00:00", 3600.0),
        ("01:02:03", 1 * 3600 + 2 * 60 + 3),
        ("00:00:01.5", 1.5),
        ("2:03:04.567", 2 * 3600 + 3 * 60 + 4.567),
    ],
)
def test_parse_dfxp_time_expr_hms(expr, expected):
    assert parse_dfxp_time_expr(expr) == expected


@pytest.mark.parametrize(
    "expr",
    [
        "abc",
        "1:2:3",          # minutes/seconds not zero‑padded
        "1:02",           # missing component
        "1:02:03:04",     # too many components
        "12xs",           # invalid suffix
        "12.3.4",         # malformed number
    ],
)
def test_parse_dfxp_time_expr_invalid_returns_none(expr):
    assert parse_dfxp_time_expr(expr) is None


# ----------------------------------------------------------------------
# dfxp2srt tests
# ----------------------------------------------------------------------
def _make_dfxp(root_content: str) -> str:
    """
    Helper that wraps provided inner XML with the required TTML namespace
    declarations.
    """
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<ttml:tt xmlns:ttml="http://www.w3.org/ns/ttml" '
        'xmlns:ttaf1="http://www.w3.org/2006/10/ttaf1">'
        f"{root_content}"
        "</ttml:tt>"
    )


def _norm(s: str) -> str:
    """Collapse whitespace to a single space and strip leading/trailing space."""
    return re.sub(r"\s+", " ", s).strip()


def test_dfxp2srt_simple_conversion():
    dfxp = _make_dfxp(
        """
        <ttml:body>
          <ttml:div>
            <ttml:p begin="0:00:01.5" end="0:00:04.0">
              Hello<ttml:br/>World
            </ttml:p>
          </ttml:div>
        </ttml:body>
        """
    )
    srt = dfxp2srt(dfxp)

    expected_time = f"{srt_subtitles_timecode(1.5)} --> {srt_subtitles_timecode(4.0)}"
    expected = f"1\n{expected_time}\nHello World"
    assert _norm(srt) == _norm(expected)


def test_dfxp2srt_uses_dur_when_end_missing():
    dfxp = _make_dfxp(
        """
        <ttml:body>
          <ttml:div>
            <ttml:p begin="2s" dur="3s">
              Foo<ttml:br/>Bar
            </ttml:p>
          </ttml:div>
        </ttml:body>
        """
    )
    srt = dfxp2srt(dfxp)

    begin = 2.0
    end = 5.0  # 2 + 3
    expected_time = f"{srt_subtitles_timecode(begin)} --> {srt_subtitles_timecode(end)}"
    expected = f"1\n{expected_time}\nFoo Bar"
    assert _norm(srt) == _norm(expected)


def test_dfxp2srt_skips_paragraph_without_begin():
    dfxp = _make_dfxp(
        """
        <ttml:body>
          <ttml:div>
            <ttml:p end="5s">NoBegin</ttml:p>
            <ttml:p begin="1s" end="2s">Valid</ttml:p>
          </ttml:div>
        </ttml:body>
        """
    )
    srt = dfxp2srt(dfxp)

    # The first <p> lacks a begin attribute, so it is skipped, but the index
    # counter still increments. Hence the valid subtitle gets index 2.
    expected_time = f"{srt_subtitles_timecode(1.0)} --> {srt_subtitles_timecode(2.0)}"
    expected = f"2\n{expected_time}\nValid"
    assert _norm(srt) == _norm(expected)


def test_dfxp2srt_raises_on_invalid_input():
    # No <p> elements at all
    dfxp = _make_dfxp("<ttml:body><ttml:div></ttml:div></ttml:body>")
    with pytest.raises(ValueError, match="Invalid dfxp/TTML subtitle"):
        dfxp2srt(dfxp)




def test_dfxp2srt_multiple_paragraphs_increment_index():
    dfxp = _make_dfxp(
        """
        <ttml:body>
          <ttml:div>
            <ttml:p begin="0s" end="1s">First</ttml:p>
            <ttml:p begin="2s" end="3s">Second</ttml:p>
          </ttml:div>
        </ttml:body>
        """
    )
    srt = dfxp2srt(dfxp)

    part1 = f"1\n{srt_subtitles_timecode(0)} --> {srt_subtitles_timecode(1)}\nFirst"
    part2 = f"2\n{srt_subtitles_timecode(2)} --> {srt_subtitles_timecode(3)}\nSecond"
    expected = f"{part1}\n\n{part2}\n\n"
    assert _norm(srt) == _norm(expected)
