MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    try:
        date = input("Date: ").strip()

        # Check for MM/DD/YYYY format
        if "/" in date:
            parts = date.split("/")
            if len(parts) == 3:
                mm, dd, yyyy = map(int, parts)
                if 1 <= mm <= 12 and 1 <= dd <= 31:
                    print(f"{yyyy}-{mm:02d}-{dd:02d}")
                    break

        # Check for Month DD, YYYY format
        elif "," in date:
            month_day, year = date.split(",")
            month_day = month_day.strip()
            year = year.strip()
            if " " in month_day:
                month, day = month_day.split()
                if month in MONTHS and day.isdigit():
                    mm = MONTHS.index(month) + 1
                    dd = int(day)
                    yyyy = int(year)
                    if 1 <= dd <= 31:
                        print(f"{yyyy}-{mm:02d}-{dd:02d}")
                        break

    except (ValueError, IndexError):
        pass
