vowels = ["a","e","i","o","u","A","E","I","O","U"]

def shorten():
    tweet = input("Input : ").strip()
    for char in tweet:
        if char in vowels:
            tweet = tweet.replace(char,"")
    return tweet

def main():
    print(shorten())

if __name__=="__main__":
    main()
