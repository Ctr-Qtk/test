import sys
import csv

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 4:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".csv") and not sys.argv[2].endswith(".csv"):
    sys.exit("Not a CSV file")

else:
    try:
        with open(sys.argv[1],"r") as file:
            reader = csv.DictReader(file,fieldnames=['name','house'])
            next(reader) #saute l'entête

            with open(sys.argv[2],"w",newline="") as new:
                writer = csv.DictWriter(new, fieldnames=["first","last","house"])
                writer.writeheader()

                for row in reader:
                    last, first = row['name'].split(", ")
                    house = row['house']
                    writer.writerow({"first": first, "last": last, "house":house})

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 4:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".csv") and not sys.argv[2].endswith(".csv"):
    sys.exit("Not a CSV file")
