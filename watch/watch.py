import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
   if re.search(r"<iframe(.)*><\/iframe>", s, re.IGNORECASE):
    pattern = re.search(r"(http)(s)*:\/\/(www\.)*youtube\.com\/embed\/([A-Z_0-9]+)", s, re.IGNORECASE)
    if pattern:
        match = pattern.groups()
        return "https://youtu.be/" + match[3]

if __name__ == "__main__":
    main()