import sys

def main():
    check_argv()

    try:
        file = open(sys.argv[1], "r")
        lines = file.readlines()
    except FileNotFoundError:
        sys.exit("File does not exist")

    count_lines = 0
    for line in lines:
        if empty_or_comment(line) == False:
            count_lines +=1
    print(count_lines)

def check_argv():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    if ".py" not in sys.argv[1]:
        sys.exit("Not a Python file")

def empty_or_comment(line):
    if line.isspace():
        return True
    if line.lstrip().startswith('#'):
        return True
    else:
        return False

if __name__ == "__main__":
    main()