import numpy as np
import csv
from PIL import Image
from PIL import ImageOps
import sys


def main():

    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 4:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].lower().endswith((".jpg",".png",".jpeg")):
        sys.exit("Not an image file")
    elif not sys.argv[2].lower().endswith((".jpg",".png",".jpeg")):
        sys.exit("Not an image file")
    elif sys.argv[1][-2] != sys.argv[2][-2]:
        sys.exit("extensions not matching")

    else:
        try:
            with Image.open(sys.argv[1]) as photo:
                photo = ImageOps.fit(photo,[600, 600])
                with Image.open("shirt.png") as tshirt:
                    photo.paste(tshirt,tshirt)
            photo.save(sys.argv[2])
        except FileNotFoundError:
            sys.exit("Files not found")

main()
