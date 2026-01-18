from validator_collection import checkers

email = input("Enter an email address: ")


if checkers.is_email(email):
    print("Valid")
else:
    print("Invalid")
