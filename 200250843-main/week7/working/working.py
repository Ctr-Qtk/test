import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    matches = re.fullmatch(r"^(\d{1}|1[0-2])?:?([0-5]\d)* (AM|PM) to (\d{1}|1[0-2])?:?([0-5]\d)* (AM|PM)$", s)

    if not matches:
        raise ValueError("Invalid time format")

    h1, m1, quad1, h2, m2, quad2 = matches.group(1), matches.group(2), matches.group(3), matches.group(4), matches.group(5), matches.group(6)

    h1 = int(h1)
    h2 = int(h2)
    m1 = int(m1) if m1 is not None else 0
    m2 = int(m2) if m2 is not None else 0

    # Conversion heure 1
    if quad1 == "AM" and h1 == 12:
        h1 = 0
    elif quad1 == "PM" and h1 != 12:
        h1 += 12

    # Conversion heure 2
    if quad2 == "AM" and h2 == 12:
        h2 = 0
    elif quad2 == "PM" and h2 != 12:
        h2 += 12

    return f"{h1:02}:{m1:02} to {h2:02}:{m2:02}"

if __name__ == "__main__":
    main()

