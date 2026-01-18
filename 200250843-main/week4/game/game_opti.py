from random import randint

# Get valid level
while True:
    try:
        level = int(input("Level: "))
        if level >= 1:
            break
    except ValueError:
        continue

# Generate random number
n = randint(1, level)

# Guessing loop
while True:
    try:
        guess = int(input("Guess: "))
        if guess < 1:
            continue  # Ignore invalid guesses

        if guess == n:
            print("Just right!")
            break
        print("Too small!" if guess < n else "Too large!")
    except ValueError:
        continue
