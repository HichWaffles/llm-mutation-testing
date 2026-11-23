import pytest
from hypothesis import given, strategies as st

from youtube_dl.utils import cli_bool_option


def test_missing_param_returns_empty():
    params = {}
    result = cli_bool_option(params, "--opt", "missing")
    assert result == []


def test_none_value_returns_empty():
    params = {"key": None}
    result = cli_bool_option(params, "--opt", "key")
    assert result == []


def test_non_bool_raises_assertion():
    params = {"key": 1}
    with pytest.raises(AssertionError):
        cli_bool_option(params, "--opt", "key")
    params = {"key": "true"}
    with pytest.raises(AssertionError):
        cli_bool_option(params, "--opt", "key")


def test_bool_true_no_separator():
    params = {"flag": True}
    result = cli_bool_option(params, "--enable", "flag")
    assert result == ["--enable", "true"]


def test_bool_false_no_separator():
    params = {"flag": False}
    result = cli_bool_option(params, "--enable", "flag")
    assert result == ["--enable", "false"]


def test_bool_true_with_separator():
    params = {"flag": True}
    result = cli_bool_option(params, "--enable", "flag", separator="=")
    assert result == ["--enable=true"]


def test_bool_false_with_separator():
    params = {"flag": False}
    result = cli_bool_option(params, "--enable", "flag", separator="=")
    assert result == ["--enable=false"]


def test_custom_true_false_values():
    params = {"flag": True}
    result = cli_bool_option(
        params,
        "--opt",
        "flag",
        true_value="yes",
        false_value="no",
        separator=":",
    )
    assert result == ["--opt:yes"]

    params = {"flag": False}
    result = cli_bool_option(
        params,
        "--opt",
        "flag",
        true_value="yes",
        false_value="no",
        separator=":",
    )
    assert result == ["--opt:no"]


def test_falsy_separator_behaves_like_no_separator():
    # separator is an empty string, which is falsy
    params = {"flag": True}
    result = cli_bool_option(params, "--opt", "flag", separator="")
    assert result == ["--opt", "true"]

    params = {"flag": False}
    result = cli_bool_option(params, "--opt", "flag", separator="")
    assert result == ["--opt", "false"]


@given(
    param=st.booleans(),
    separator=st.one_of(st.none(), st.text(min_size=1)),
    true_value=st.text(),
    false_value=st.text(),
    command_option=st.text(min_size=1),
)
def test_property_based_output_structure(param, separator, true_value, false_value, command_option):
    """
    For any boolean `param`, the function returns a list whose length and content
    depend on the truthiness of `separator`.
    """
    params = {"key": param}
    result = cli_bool_option(
        params,
        command_option,
        "key",
        true_value=true_value,
        false_value=false_value,
        separator=separator,
    )
    if separator:
        # separator is truthy -> single element list
        assert isinstance(result, list) and len(result) == 1
        expected = command_option + separator + (true_value if param else false_value)
        assert result[0] == expected
    else:
        # separator is falsy (None or empty string) -> two element list
        assert isinstance(result, list) and len(result) == 2
        assert result[0] == command_option
        assert result[1] == (true_value if param else false_value)
