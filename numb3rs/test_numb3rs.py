from numb3rs import validate

def main():
    test_IP_format()
    test_IP_range()

def test_IP_format():
    assert validate(r"1.2.3.4") == True
    assert validate(r"255.01.01.125") == True
    assert validate(r"1") == False
    assert validate(r"cat") == False

def test_IP_range():
    assert validate(r"255.255.255.255") == True
    assert validate(r"01.01.01.01") == True
    assert validate(r"1255.255.255.255") == False
    assert validate(r"64.128.256.512") == False

if __name__ == "__main__":
    main()
