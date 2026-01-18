from pyfiglet import Figlet
import sys
import random

figlet = Figlet()

# Check command-line arguments
if len(sys.argv) == 1:  # No font specified, use a random one
    font = random.choice(figlet.getFonts())
elif len(sys.argv) == 3 and sys.argv[1] in ("-f", "--font") and sys.argv[2] in figlet.getFonts():
    font = sys.argv[2]
else:
    sys.exit("Usage: script.py [-f FONT]")

# Set font and render text
figlet.setFont(font=font)
text = input("Input: ")
print(figlet.renderText(text))
