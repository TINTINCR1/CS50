from seasons import check

def main():
    test_check()

def test_check():
    assert check("1975-10-25") == ("1975", "10", "25")
    assert check("1975-7-3") == None
    assert check("Oct 25, 1975") == None
    assert check("2022-09-13") == ("2022", "09" ,"13")

if __name__ == "__main__":
    main()