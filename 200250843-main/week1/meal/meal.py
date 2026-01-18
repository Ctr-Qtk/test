def main():
    time = input("What time is it? ")
    if 7.0 <= convert(time) <= 8.0:
        print("breakfast time")
    elif 12.00 <= convert(time) <= 13.00:
        print("lunch time")
    elif 18.00 <= convert(time) <= 19.00:
        print("dinner time")
    else:
        print("")

def convert(time):
    h, min= time.split(":")
    h = int(h)
    min = int(min)/60
    hour = float(h +min)
    return hour

if __name__ == "__main__":
    main()
