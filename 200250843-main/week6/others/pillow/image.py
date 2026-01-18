from PIL import Image
from PIL import ImageFilter


def main():
    with Image.open("in.jpg") as img:
        print(img.size)
        print(img.format)
        img = img.rotate(90)
        img = img.filter(ImageFilter.BLUR)
        img = img.filter(ImageFilter.FIND_EDGES)
        img.save("out.jpg")

main()
