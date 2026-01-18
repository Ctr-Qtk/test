def convert(smile) :
    smile = smile.replace(":)","🙂").replace(":(","🙁")
    return smile

def main():
    phrase = input("Please write a sentence containing :) or :( : \n")
    print(f"{convert(phrase)}")

main()
