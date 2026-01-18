from datetime import date
from datetime import datetime
import time
import sys
import inflect
p = inflect.engine()

def get_birth(birth):
    try:
        birth = datetime.strptime(birth, "%Y-%m-%d").date()
    except ValueError:
            sys.exit("Invalid date format")
    return birth

def get_age(birth):
    today = date.today()
    days = (today - birth).days
    return days * 24 * 60

def main():
    birth = get_birth(input("Date of Birth: ").strip())
    age = get_age(birth)
    print(f"{p.number_to_words(age,andword='').capitalize()} minutes")


if __name__ == "__main__":
    main()
