import re
import sys


def main():
    print(count(input("Input: ")))

def count(s):
    pattern = re.findall(r"\bum\b", s, re.IGNORECASE)

    return len(pattern)

if __name__ == "__main__":
    main()