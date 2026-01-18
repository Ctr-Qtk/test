filename = input("What's the name of the file ? ")
file = filename.lower().strip().split(".")[-1]

match file:
    case "gif":
        print(f"image/gif")
    case "jpeg" | "jpg" :
        print(f"image/jpeg")
    case "png":
        print(f"image/png")
    case "pdf" | "zip":
        print(f"application/{file}")
    case "txt":
        print(f"text/plain")
    case _:
        print(f"application/octet-stream")
