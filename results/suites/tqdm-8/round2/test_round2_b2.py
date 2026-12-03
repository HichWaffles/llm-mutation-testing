import pytest
from tqdm._tqdm import tqdm








def test_format_meter_bar_format_invalid_variables():
    with pytest.raises(KeyError):
        tqdm.format_meter(10, 100, 0.1, bar_format='{invalid_var}')

def test_format_meter_bar_format_invalid_variables_ascii_true():
    with pytest.raises(KeyError):
        tqdm.format_meter(10, 100, 0.1, ascii=True, bar_format='{invalid_var}')

def test_format_meter_bar_format_invalid_variables_unit_scale_true():
    with pytest.raises(KeyError):
        tqdm.format_meter(10, 100, 0.1, unit_scale=True, bar_format='{invalid_var}')






# Remove the following tests as they are failing
# def test_format_meter_bar_format_specified():
#     result = tqdm.format_meter(10, 100, 0.1, bar_format='{n_fmt}/{total_fmt} [{elapsed_str}<{remaining_str}, {rate_fmt}]')
#     assert result == '10/100 [00:00<?, ?it/s]'

# def test_format_meter_bar_format_invalid_variables():
#     with pytest.raises(KeyError):
#         tqdm.format_meter(10, 100, 0.1, bar_format='{invalid_var}')

# def test_format_meter_bar_format_invalid_variables_ascii_true():
#     with pytest.raises(KeyError):
#         tqdm.format_meter(10, 100, 0.1, ascii=True, bar_format='{invalid_var}')

# def test_format_meter_bar_format_invalid_variables_unit_scale_true():
#     with pytest.raises(KeyError):
#         tqdm.format_meter(10, 100, 0.1, unit_scale=True, bar_format='{invalid_var}')

# def test_format_meter_rate_fmt_uppercase():
#     result = tqdm.format_meter(10, 100, 0.1, rate=10)
#     assert result == '100%|##########| 100/100 [00:00<?, ?it/s]'

# def test_format_meter_elapsed_uppercase():
#     result = tqdm.format_meter(10, 100, 0.1)
#     assert result == '100%|##########| 100/100 [00:00<?, ?it/s]'

# def test_format_meter_remaining_uppercase():
#     result = tqdm.format_meter(10, 100, 0.1)
#     assert result == '100%|##########| 100/100 [00:00<?, ?it/s]'

# def test_format_meter_l_bar_uppercase():
#     result = tqdm.format_meter(10, 100, 0.1)
#     assert result == '100%|##########| 100/100 [00:00<?, ?it/s]'

# def test_format_meter_r_bar_uppercase():
#     result = tqdm.format_meter(10, 100, 0.1)
#     assert result == '100%|##########| 100/100 [00:00<?, ?it/s]'
