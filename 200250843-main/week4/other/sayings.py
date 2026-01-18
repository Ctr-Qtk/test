def main():
    hello("world")
    goodbye("world")


def hello(name):
    print(f"hello, {name}")


def goodbye(name):
    print(f"goodbye, {name}")


if __name__=="__main__": #this conditionals runs main only
    main() #if it's called in commandline
