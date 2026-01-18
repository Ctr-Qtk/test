answer = input ("What is the Answer to the Great Question of Life, the Universe, and Everything? \n")
answer = answer.strip().lower()

print("Yes" if answer == "forty-two" or answer == "forty two" or answer == "42" else "No")
