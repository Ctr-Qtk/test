import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python script.py filename.py")

filename = sys.argv[1]
if not filename.endswith(".py"):
    sys.exit("Not a Python file")

try:
    with open(filename, "r") as file:
        lines = file.readlines()

    # Count non-empty, non-comment lines
    count = sum(1 for line in lines if line.strip() and not line.strip().startswith("#"))

    print(count)
except FileNotFoundError:
    sys.exit("File not found")
