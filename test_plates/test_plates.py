from plates import is_valid

def main():
    test_min()
    test_max()
    test_alpha()
    test_numbers()
    test_punctuation()

def test_min():
   assert is_valid('CS') == True
   assert is_valid('A') == False

def test_max():
    assert is_valid('ABCDEF') == True
    assert is_valid('ABCDEFG') == False

def test_alpha():
    assert is_valid('CS50') == True
    assert is_valid('50CS') == False

def test_numbers():
    assert is_valid('AAA222') == True
    assert is_valid('AAA2AA') == False
    assert is_valid('22') == False
    assert is_valid('CS05') == False

def test_punctuation():
    assert is_valid('ABCDE5') == True
    assert is_valid('ABCD,5') == False

if __name__ == "__main__":
    main()
