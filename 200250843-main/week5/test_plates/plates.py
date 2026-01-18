def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not (2 <= len(s) <= 6):
        return False

    if not s[0:2].isalpha():
        return False

    if not s.isalnum():
        return False

    has_digit = False #assuming no digits have been found
    for i, char in enumerate(s):
        if char.isdigit():
            if char=='0' and has_digit == False:
                return False
            has_digit = True
        elif has_digit:
            return False

    return True

if __name__ == "__main__":
    main()
