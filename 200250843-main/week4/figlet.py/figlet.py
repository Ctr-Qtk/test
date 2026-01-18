from pyfiglet import Figlet
import sys
import random

figlet = Figlet()

# zero commandline argument -> output random font
if len(sys.argv) < 2:
    text = input("Input: ")
    police = random.choice(figlet.getFonts())
    figlet.setFont(font=police)
    print(figlet.renderText(text))

# 2 commande line
elif len(sys.argv) == 3:
    if sys.argv[1] not in ("-f","--font"):
        sys.exit("error 1")
    if sys.argv[2] not in figlet.getFonts():
        sys.exit("error 2")
    else:
        text = input("Input : ")
        figlet.setFont(font=sys.argv[2])
        print(figlet.renderText(text))
else:
    sys.exit("error 3")

