def main():
    with open("alice.txt", "r") as f:
        contents = f.readlines() #make contents a LIST

    chapter1 = contents[52:261]
    with open("chapter1.txt", "w") as f:
        f.writelines(chapter1)

main()
