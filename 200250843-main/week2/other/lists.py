WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5}

def main():
    print("Welcome to Spelling Bee!")
    print("Your letters are: A I P C R H G")
    for word, points in WORDS.items():
        print(f"{word} is worth {points} points")

    while len(WORDS) > 0:
        print(f"{len(WORDS)} words left!")
        guess = input("Guess a word: ")
        if guess == "GRAPHIC":
            WORDS.clear()
            print("You've won!")
        if guess in WORDS.keys():
            points = WORDS.pop(guess) #take out the value from the dic
            print(f"Good job! You scored {points}!")
    print("that's it, that's the game!")

main()
