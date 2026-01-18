import sys

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 3:
    sys.exit("Too many command-line arguments")
elif not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python file")
else:
    try:
        count = 0
        with open(sys.argv[1], "r") as file:
            contents = file.readlines()
            for content in contents:
                if content.strip() and not content.strip().startswith("#"):
                    count += 1
        print(count)
    except FileNotFoundError:
        sys.exit("File not found")


