import re, random, string, secrets

SPECIAL_CHARACTERS = "!@#$%&?"
LEVELS = ["Weak", "Okay", "Good", "Strong", "Vault"]
MINIMUM_LENGTH = 8


def generatePassword(length: int, include_caps: bool, include_nums: bool, include_special_characters: bool) -> str:
    
    chars = string.ascii_lowercase
    
    password_list = []
    password_list.append(secrets.choice(string.ascii_lowercase))

    if include_caps:
        chars += string.ascii_uppercase
        password_list.append(secrets.choice(string.ascii_uppercase))
        
    if include_nums:
        chars += string.digits
        password_list.append(secrets.choice(string.digits))

    if include_special_characters:
        chars += SPECIAL_CHARACTERS
        password_list.append(secrets.choice(SPECIAL_CHARACTERS))

    remaining_length = max(0, length - len(password_list))

    if remaining_length > 0:
        filler_chars = [secrets.choice(chars) for _ in range(remaining_length)]
        password_list.extend(filler_chars)

    random.shuffle(password_list)

    return "".join(password_list)

def evaluatePassword(password: str) -> str:

    score = 0
    score += len(password) >= 12
    score += bool(re.search(r"[A-Z]", password))
    score += bool(re.search(r"\d", password))

    escaped_specials = re.escape(SPECIAL_CHARACTERS)
    special_pattern = r"[" + escaped_specials + r"]"
    score += bool(re.search(special_pattern, password))

    score = min(score, len(LEVELS) - 1)

    return LEVELS[score]

def main():
    length = 0
    while True:
        try:
            length = int(input(f"Enter the length of the password (min {MINIMUM_LENGTH}): "))
            if length < MINIMUM_LENGTH:
                print(f"Length must be atleast {MINIMUM_LENGTH}. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a number.")
        
    caps_choice = input("Do you want to include Capital letters? (Enter y or n): ").lower() == "y"
    nums_choice = input("Do you want to include numbers? (Enter y or n): ").lower() == "y"
    special_characters_choice = input("Do you want to include Special Characters? (Enter y or n): ").lower() == "y"

    password = generatePassword(length, caps_choice, nums_choice, special_characters_choice)
    level = evaluatePassword(password)

    print("\n" + "="*30)
    print(f"New Password = {password}")
    print(f"Level: {level}")
    print("="*30)

if __name__ == "__main__":
    main()