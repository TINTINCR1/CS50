import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    if re.search(r"^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$", ip):
        ip_numbers = ip.split(".")
        for _ in ip_numbers:
            if int(_) < 0 or int(_) > 255:
                return False
        return True
    else:
        return False


if __name__ == "__main__":
    main()