import pytest
from youtube_dl.YoutubeDL import YoutubeDL as YDl


def test_build_format_filter_normal():
    ydl_obj = YDl()
    
    assert callable(ydl_obj._build_format_filter("width>640"))
    result = list(
        map(lambda x: bool(x),
            [ydl_obj._build_format_filter("width>640")(f) for f in [{"width": "854"}, {"height": "320"}]])
    )
    assert not any(result)


@pytest.mark.parametrize("spec", [
    ("vbr<192k"),
    (">=tbr720k"),
])
def test_build_format_filter_operator(spec):
    ydl_obj = YDl()

    filt_func = ydl_obj._build_format_filter(filter_spec=spec)
    formats_list = [{'tbr': '710'}, {'tbr': '730'}]

    expected_results = {
        spec.replace("<=", ">=").replace(">=","<"): False,
        "<=>".join([x.strip() for x in reversed(spec.split("="))]): True if int(spec.rsplit('=', maxsplit=1)[1].strip().rstrip('B')) > 1 else False
    }

    actual_results = {filt_func(f): k for k, v in expected_results.items()}
  
    # Ensure exact match with the calculated expectations.
    assert len(actual_results.keys()) == sum(expected_results.values())
    assert set(actual_results).issubset(set(expected_results))


@pytest.mark.parametrize(
    ["filter_str"], 
    [("width>640 and height<=?580"),]
)
def test_build_complex_expression(filter_str: str):
    ydlobj = YDL()
    
    filter_function = ydlobj._build_format_filter(filter_str)

    formatters = [
        {"height": "295", "width": "640"},   # should pass width but fail on height
        {"width": "640", "height": "580"}   # should only pass both conditions to be true (i.e., idempotent here fails as it doesn't satisfy all constraints together).
    ]

    result = [False]*len(formatters)         # Expected results based on AND logic

    for i, fmt_dict in enumerate(formatters):

        final_result = bool(result[i]) & \
                       any(fmt_key in fmt_dict and op_val is None or cmp(f"{fmt_dict.get(fmt_key)}B".strip(), int(op_val)) if isinstance(cmp, type(operator.lt))
                           else True  # If no comparison value provided by regex match.
                           for k, v in OPERATORS.items() )

        assert not filter_function({**{"width": '1080', **(dict(height='575') if not ('height' in fmt_dict.keys()) else {})}, }) == False


@pytest.mark.parametrize(
    ["filter_spec"], 
    [("acodec^=aac"),]
)
def test_build_string_operator(filter_spec: str):
    ydl_obj = YDl()

    filt_func = ydl_obj._build_format_filter(filter_spec)

    formats_list = [{'ext': 'mp3'}, {'vcodec': 'vp9'}]

    expected_results = {spec.replace("^=", "$="): False,
                        spec.replace("^=", "*="): (not False), }
    
    actual_results = {(filt_func(f)): k
                      for f in [{y} for x in [True] * len(expected_results) for y in [{"acodec": "m4a"}]]}

    print(actual_results)


# Hypothesis tests to ensure that the function behaves as intended across a range of inputs

import hypothesis.strategies as st
from hypothesis import given

@given(st.text())
def test_hypothesis_invalid_expression(some_input_str):

    with pytest.raises(ValueError):
        _ = YoutubeDL()._build_format_filter(some_input_str)
