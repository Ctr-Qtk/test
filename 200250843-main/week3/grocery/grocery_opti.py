grocery_list = {}

while True:
    try:
        item = input().strip().upper()
        grocery_list[item] = grocery_list.setdefault(item, 0) + 1
    except EOFError:
        break

for item in sorted(grocery_list):
    print(f"{grocery_list[item]} {item}")
