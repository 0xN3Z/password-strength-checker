import re

COMMON_PASSWORDS = [
    "123456", "password", "123456789", "qwerty",
    "admin", "letmein", "welcome", "iloveyou"
]

def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) < 8:
        feedback.append("Password is too short (minimum 8 characters).")
    else:
        score += 1

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Special characters
    if re.search(r"[@$!%*?&]", password):
        score += 1
    else:
        feedback.append("Add at least one special character (@$!%*?&).")

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        return "Very Weak", ["This password is too common."]

    # Final strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


if __name__ == "__main__":
    pwd = input("Enter password: ")
    strength, notes = check_password_strength(pwd)

    print("\nPassword Strength:", strength)
    if notes:
        print("Feedback:")
        for note in notes:
            print("- " + note)
