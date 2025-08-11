def main():
    twttr = input("Input: ")
    new_twttr = shorten(twttr)
    print("Output: " + new_twttr)


def shorten(word):
    new_word = ""
    for letter in word:
        if not letter.lower() in ["a","e","i","o","u","A", "E", "I", "O", "U"]:
            new_word += letter
    return new_word


if __name__ == "__main__":
    main()

