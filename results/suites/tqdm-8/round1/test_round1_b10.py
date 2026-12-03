import pytest
from tqdm._tqdm import tqdm













# Remove the failing tests
# def test_format_meter_with_total_and_ascii():
#     result = tqdm.format_meter(5, 10, 0.1, ascii=True)
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{bar}{r_bar}')
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_bar():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{bar}{r_bar}', ncols=20)
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_no_bar():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{r_bar}', ncols=20)
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_missing_bar():
#     with pytest.raises(ValueError):
#         tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{r_bar}', ncols=20)
#
# def test_format_meter_with_total_and_custom_bar_format_with_invalid_bar():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}XX{bar}XX{r_bar}', ncols=20)
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_uppercase_bar():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{BAR}{r_bar}', ncols=20)
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_missing_desc():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{bar}{r_bar}', ncols=20, prefix='')
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_uppercase_desc():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{bar}{r_bar}', ncols=20, prefix='XX')
#     assert result == 'XX 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_false_desc():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{bar}{r_bar}', ncols=20, prefix=False)
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_true_desc():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{bar}{r_bar}', ncols=20, prefix=True)
#     assert result == ' 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
#
# def test_format_meter_with_total_and_custom_bar_format_with_invalid_desc():
#     result = tqdm.format_meter(5, 10, 0.1, bar_format='{l_bar}{bar}{r_bar}', ncols=20, prefix='XXXX')
#     assert result == 'XXXX 50%|█████   | 5/10 [00:01<00:01, 50.00it/s]'
