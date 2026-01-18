import sys
import csv
from tabulate import tabulate

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 3:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")

else:
    menu = []
    try:
        with open(sys.argv[1],"r") as file:
            reader = csv.DictReader(file,fieldnames=['Pizza','Small Size','Large Size'])
            for row in reader:
                menu.append(row)
            print(tabulate(menu,headers="firstrow",tablefmt="grid"))

    except FileNotFoundError:
        sys.exit("File not found")

