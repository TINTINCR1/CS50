import sys
import csv

def main():
    check_argv()
    output = []
    try:
        with open(sys.argv[1], 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            for row  in reader:
                name = row["name"].split(",")
                output.append({'first': name[1].lstrip() , 'last': name[0].lstrip() , 'house': row["house"]       })

    except FileNotFoundError:
        sys.exit("Could not read invalid_file.csv")

    with open(sys.argv[2], 'w') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["first", "last", "house"])
            writer.writerow({'first': "first", 'last': 'last', 'house': 'house' })
            for row in output:
                 writer.writerow({"first": row['first'], "last": row['last'], "house": row["house"]})

def  check_argv():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    if ".csv" not in sys.argv[1] or ".csv" not in sys.argv[2]:
        sys.exit("Could not read invalid_file.csv")

if __name__ == "__main__":
    main()


