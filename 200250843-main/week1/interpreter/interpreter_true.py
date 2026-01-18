def interpreter(exp):
    exp = expression.strip()
    x, op, y = exp.split(" ")
    # Appliquer l'opération en fonction de l'opérateur
    if op == "+":
        return x + y
    elif op == "-":
        return x - y
    elif op == "*":
        return x * y
    elif op == "/":
        return x / y if y != 0 else "Erreur : division par zéro"
    else:
        return "Opérateur invalide"

# Exemple d'utilisation
expression = input("Entrez une expression (ex: 3 + 4) : ")
resultat = interpreter(expression)
print(resultat)
