operation = input("Please write an arithmetic operation: ")
#x, y, z, = operation.split(" ")
result = eval(operation)
#x = int(x)
#z = int(z)

#result = eval(f"{x}{y}{z}") #permet de lire " 3 + 2 " et le coder !!!
print(float(result))
