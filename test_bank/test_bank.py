from bank import value

def main():
    test_value_zero()
    test_value_twenty()
    test_value_hundred()

def test_value_zero():
   assert value('hello') == int(0)
   assert value('HELLO') == int(0)

def test_value_twenty():
    assert value('Hi') == int(20)
    assert value('Hey') == int(20)

def test_value_hundred():
    assert value('good') == int(100)
    assert value('cat') == int(100)