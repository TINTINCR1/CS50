from um import count

def test_UP_low_case():
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2

def test_word_w_um():
    assert count("yummi") == 0

def space_um():
    assert count("Hello um world") == 1
    assert count("um?") == 1

    

