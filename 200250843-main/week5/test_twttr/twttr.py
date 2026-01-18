vowels = ["a","e","i","o","u","A","E","I","O","U"]

def shorten(tweet):
    tweet = tweet.strip()
    for char in tweet:
        if char in vowels:
            tweet = tweet.replace(char,"")
    return tweet

def main():
    tweet = input("Input : ")
    print(shorten(tweet))

if __name__=="__main__":
    main()
