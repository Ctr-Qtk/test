from random import randint

#Setting level condition
while True:
    try :
        level = int(input("Level: "))
        if level >= 1:
            break
    except ValueError:
        pass

#Game
n = randint(1,level)

while True:
    try :
        guess = int(input("Guess: "))
        while guess < 1:
            guess = int(input("Guess: "))
        if guess == n:
            print("Just right!")
            break
        elif guess < n:
            print("Too small!")
        else:
            print("Too large!")
    except ValueError:
        pass

