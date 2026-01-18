def get_int(prompt):
  while True:
    try:
      a = input(prompt)
      x,y = a.split("/")
      if int(x) > int(y):
         pass
      else:
        return int(round((int(x)/int(y))*100))
    except (ValueError, ZeroDivisionError):
       pass


def main():
    x = get_int("Fraction: ")
    if x <= 1:
       print("E")
    elif x >= 99:
       print("F")
    else:
       print(f"{x}%")

main()
