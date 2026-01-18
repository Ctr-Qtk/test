def main():
    greeting = input("Greeting : ")
    print(f"${value(greeting)}")

def value(greeting):
    greeting = greeting.strip()
    if "hello" in greeting:
        return 0
    elif "Hello" in greeting:
        return 0
    elif greeting.startswith("h"):
        return 20
    elif greeting.startswith("H"):
        return 20
    else:
        return 100

if __name__=="__main__":
    main()


