from datetime import date
import re
import sys
import inflect

p = inflect.engine()

def main():
    date_of_birth = input("Date of Birth: ")
    try:
        YYYY,MM,DD = check(date_of_birth)
    except:
        sys.exit("Invalid Date")
    new_date_of_birth = date(int(YYYY),int(MM),int(DD))
    today_day = date.today()
    number_of_days = today_day - new_date_of_birth
    number_of_minutes = number_of_days.days * 24 * 60
    words = p.number_to_words(number_of_minutes, andword="")

    print(words.capitalize() + " minutes")

def check(date_of_birth):
    if re.search(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$", date_of_birth):
        YYYY,MM,DD = date_of_birth.split("-")
        return YYYY,MM,DD

if __name__ == "__main__":
    main()
