from random import randint


def main():
    level = get_level()
    score = 0
    print(f"You choose level {level}, generating an operation...")
    print("Please solve :")
    for i in range(10):
        x,y = generate_integer(level),generate_integer(level)
        answer = x + y
        count = 0
        while count < 3:
            try:
                print(x,"+",y,"= ",end='')
                guess = int(input())
                if guess != answer:
                    print("EEE")
                else:
                    score += 1
                    break
            except ValueError:
                print("EEE")
            count += 1
        if count == 3:
            print(x,"+",y,"=",answer)
    print(score)

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if 1 <= level <= 3:
                return level
        except ValueError:
            pass

def generate_integer(level):
    if level == 1:
        return randint(0, 9)  # Ensures 0-9 range for level 1
    return randint(10**(level-1), 10**level - 1)


if __name__ == "__main__":
    main()
