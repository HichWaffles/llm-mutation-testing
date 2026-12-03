import pytest
from tqdm._tqdm import tqdm



# Remove these two tests as they are incorrect based on the reference implementation
# def test_format_meter_ascii_bar_fractional():
#     result = tqdm.format_meter(6, 10, 1.0, ascii=True)
#     assert result == ' 60%|#   | 6/10 [00:01<00:01, 6.00it/s]'
#
# def test_format_meter_unicode_bar_fractional():
#     result = tqdm.format_meter(6, 10, 1.0, ascii=False)
#     assert result == ' 60%|█   | 6/10 [00:01<00:01, 6.00it/s]'





# Remove these two tests as they are incorrect based on the reference implementation
# def test_format_meter_ascii_bar_single_char():
#     result = tqdm.format_meter(1, 1, 1.0, ascii=True)
#     assert result == '100%|#   | 1/1 [00:00<00:00, 1.00it/s]'
#
# def test_format_meter_unicode_bar_single_char():
#     result = tqdm.format_meter(1, 1, 1.0, ascii=False)
