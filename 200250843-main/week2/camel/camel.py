camelname = input("What's your name in camelcase ?")
camellower = []
for char in camelname:
    if char.isupper():
        camellower.append("_")
    camellower.append(char.lower())
print(''.join(camellower).strip("_"))

#Optimized

#camelname = input("What's your name in camelCase? ")
#snake_case = "".join("_" + char.lower() if char.isupper() else char for char in camelname).strip("_")
#print(snake_case)
