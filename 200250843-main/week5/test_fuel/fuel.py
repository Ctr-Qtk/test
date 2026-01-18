def main():
    x = input("Fraction: ")
    x =convert(x)
    print(gauge(x))

def convert(prompt):
    try:
      x,y = prompt.split("/")
      if int(y) == 0:
         raise ZeroDivisionError
      elif int(x) > int(y):
         raise ValueError
      else:
         return (round((int(x)/int(y))*100))
    except (ValueError, ZeroDivisionError):
      raise ValueError("Invalid input")

def gauge(percentage):
   if percentage <= 1:
      return("E")
   elif percentage >= 99:
      return("F")
   else:
       return(f"{percentage}%")

if __name__ == "__main__":
   main()
