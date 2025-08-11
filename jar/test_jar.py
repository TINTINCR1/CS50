from jar import Jar

def test_init():
    jar = Jar()
    assert jar.capacity == 12
    jar1 = Jar(3)
    assert jar1.capacity == 3

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5
    jar.deposit(5)
    assert jar.size == 10

def test_withdraw():
    jar = Jar()
    jar.deposit(4)
    assert jar.size == 4
    jar.withdraw(1)
    assert jar.size == 3