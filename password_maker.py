import secrets
import string

def safe_slice(s, start, length):
    """
    Safely slice a substring from 's' starting at 'start' with 'length' characters.
    Returns an empty string if 'start' is out of bounds.
    """
    if len(s) >= start + length:
        return s[start:start+length]
    return s[start:] if start < len(s) else ''

def ask_fullname():
    """
    Prompt the user to input their full name.
    Ensures the name has at least 5 characters.
    """
    while True:
        fullname = input("ENTER FULL NAME: ").strip()
        if len(fullname) >= 5:
            return fullname
        print("Name must be at least 5 characters. Try again.")

def ask_birth_year():
    """
    Prompt the user to input their birth year.
    Ensures the input is a 4-digit numeric string.
    """
    while True:
        birth = input("ENTER your year of birth (e.g. 1990): ").strip()
        if birth.isdigit() and len(birth) == 4:
            return birth
        print("Enter a 4-digit year (e.g. 1990). Try again.")

def make_random_segment(length=3, alphabet=None):
    """
    Generate a secure random string segment of specified length.
    Uses the provided alphabet or defaults to digits.
    """
    if alphabet is None:
        alphabet = string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def generate_password(fullname, birth, use_special=True):
    """
    Generate a password by combining random segments, parts of the full name, 
    birth year, and optionally a special character.
    """
    part1 = safe_slice(fullname, 0, 4)
    part2 = safe_slice(fullname, 4, 4)
    part3 = safe_slice(fullname, 7, 4)

    rand1 = make_random_segment(3, string.digits)
    rand2 = make_random_segment(3, string.ascii_lowercase + string.digits)

    special = ''
    if use_special:
        special = secrets.choice('!@#$%^&*')

    password = f"{rand1}{part1}{birth[:4]}{rand2}{part3}{special}"
    return password

def main():
    fullname = ask_fullname()
    birth = ask_birth_year()
    pwd = generate_password(fullname, birth, use_special=True)
    print("\nYour password is:", pwd)

if __name__ == "__main__":
    main()
