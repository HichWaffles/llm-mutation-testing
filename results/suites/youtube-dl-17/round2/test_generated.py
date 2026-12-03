import pytest
from youtube_dl.utils import cli_bool_option

def test_cli_bool_option_true_no_separator():
    params = {'option': True}
    result = cli_bool_option(params, '--option', 'option')
    assert result == ['--option', 'true']

def test_cli_bool_option_false_no_separator():
    params = {'option': False}
    result = cli_bool_option(params, '--option', 'option')
    assert result == ['--option', 'false']

def test_cli_bool_option_true_with_separator():
    params = {'option': True}
    result = cli_bool_option(params, '--option', 'option', separator='=')
    assert result == ['--option=true']

def test_cli_bool_option_false_with_separator():
    params = {'option': False}
    result = cli_bool_option(params, '--option', 'option', separator='=')
    assert result == ['--option=false']

def test_cli_bool_option_missing_param():
    params = {}
    result = cli_bool_option(params, '--option', 'option')
    assert result == []

def test_cli_bool_option_non_bool_param():
    params = {'option': 'true'}
    with pytest.raises(AssertionError):
        cli_bool_option(params, '--option', 'option')
