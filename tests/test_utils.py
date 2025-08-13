import pytest
from utils import add_numbers, get_current_time

def test_add_numbers():
    assert add_numbers(3, 4) == 7
    assert add_numbers(-1, 1) == 0

def test_get_current_time_format():
    time_str = get_current_time()
    assert len(time_str) == 19  # Format: YYYY-MM-DD HH:MM:SS
    assert time_str[4] == "-" and time_str[7] == "-"
