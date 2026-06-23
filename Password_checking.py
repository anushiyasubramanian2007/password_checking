import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Check length
    if len(password) < 8:
        return " Weak Password - Too short (minimum 8 characters required)"
    else:
        score += 1

    # Check for uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add uppercase letters [A-Z]")

    # Check for lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add lowercase letters [a-z]")

    # Check for digits
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add numbers [0-9]")

    # Check for symbols
    if any(char in "!@#$%^&*()_+-=[]{}|;':\",./<>?" for char in password):
        score += 1
    else:
        feedback.append("Add special symbols [!@#$%^&*]")

    # Determine strength
    if score <= 2:
        strength = " Weak Password"
    elif score == 3 or score == 4:
        strength = " Medium Password"
    else:
        strength = " Strong Password"

    result = f"\nPassword: {'*' * len(password)}"
    result += f"\nStrength: {strength}"
    result += f"\nScore: {score}/5"

    if feedback:
        result += f"\nTips to improve: {', '.join(feedback)}"

    return result


# Main program
print("=" * 40)
print("    PASSWORD STRENGTH CHECKER")
print("=" * 40)

password = input("\nEnter your password: ")
print(check_password_strength(password))