from working import convert
import pytest

def test_format():
    with pytest.raises(ValueError):
         convert('9 AM to 9 PM')
         convert('9 AM - 17 PM')
         convert("9 AM5 PM")
         convert("9 AM - 5 PM")

def test_time():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert('9:00 AM to 5:00 PM') == "09:00 to 17:00"
    assert convert('10:00 AM to 5:00 PM') == "10:00 to 17:00"

def test_hr():
    with pytest.raises(ValueError):
        convert("14 PM to 16 PM")
        convert("9:0 AM to 5:0 PM")

def test_min():
    with pytest.raises(ValueError):
        convert('9:60 AM to 9:80 PM')
    with pytest.raises(ValueError):
        convert("9:72 to 6:30")
