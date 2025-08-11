import re
import sys

def main():
    print(convert(input("Hours: ")))

def convert(s):
    pattern = re.search(r"^(([0-9][0-2]*):*([0-5][0-9])*) ([A-P]M) to (([0-9][0-2]*):*([0-5][0-9])*) ([A-P]M)$", s)

    if pattern:
        match = pattern.groups()
        if int(match[1]) > 12 or int(match[5]) > 12:
            raise ValueError
        start = format(match[1], match[2], match[3])
        end = format(match[5], match[6], match[7])

        return start + " to " + end
    else:
        raise ValueError

def format(hr, min, am_pm):
    if am_pm == 'PM':
        if int(hr) == 12:
            new_hr = 12
        else:
            new_hr = int(hr) + 12
    else:
        if int(hr) == 12:
            new_hr = 0
        else:
            new_hr = int(hr)

    if min == None:
        new_min = ":00"
        new_time = str(f"{new_hr:02}") + str(new_min)
    else:
        new_time = str(f"{new_hr:02}") + ":" + str(min)
    return new_time

if __name__ == "__main__":
    main()