import re

def main():
    IP = input("IPv4 adress: ")
    print(validate(IP))

def validate(ip):
    try:
        if re.search(r"^((25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)\.){3}"
             r"(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)$", ip):
            return True
        else:
            return False
    except (ValueError):
        raise ValueError ("False, invalid output")

if __name__ == "__main__":
    main()
