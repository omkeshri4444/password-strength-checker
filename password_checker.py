import string

def check_password(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    # Check numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add a number.")

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    # Determine password strength
    if score <= 2:
        strength = "WEAK"
    elif score <= 3:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    print("\n------ PASSWORD ANALYSIS ------")
    print("Password Strength:", strength)
    print("Score:", score, "/ 5")

    if suggestions:
        print("\nSuggestions to improve:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("\nExcellent! All basic checks passed.")

    print("--------------------------------")


print("================================")
print("     PASSWORD STRENGTH CHECKER")
print("================================")

password = input("Enter your password: ")

check_password(password)