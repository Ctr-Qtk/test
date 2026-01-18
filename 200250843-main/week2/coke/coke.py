def main():
    due = 50
    print(f"Amount Due: {due}")
    coin = int(input("Insert Coin: "))
    while due > 0:
        while coin not in (5,10,25):
            print(f"Amount Due: {due}")
            coin = int(input("Insert Coin: "))
        due -= coin
        if due <= 0:
            print(f"Change Owed: {abs(due)}")
        else:
            print(f"Amount Due: {due}")
            coin = int(input("Insert Coin: "))

main()
