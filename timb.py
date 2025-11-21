# passwords.py
# Enhancement: Added feedback messages for missing complexity (e.g., "Add numbers", "Add uppercase letters")
# This gives users hints on how to make their password stronger.


def password_hint(password):
    """Suggest improvements for password complexity."""
    hints = []
    if not word_has_character(password, LOWER):
        hints.append("add lowercase letters")
    if not word_has_character(password, UPPER):
        hints.append("add uppercase letters")
    if not word_has_character(password, DIGITS):
        hints.append("add numbers")
    if not word_has_character(password, SPECIAL):
        hints.append("add special characters")

    if hints:
        return "Consider making your password stronger: " + ", ".join(hints) + "."
    return ""


# ==== CONSTANTS (Character sets) ====
LOWER = list("abcdefghijklmnopqrstuvwxyz")
UPPER = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
DIGITS = list("0123456789")
SPECIAL = list("!@#$%^&*()-_=+[]{}|;:\"',.<>?/~`")


# ==== FUNCTION DEFINITIONS ====

def word_in_file(word, filename, case_sensitive=False):
    """
    Check if a word is in a file (one word per line).
    Returns True if found, False otherwise.
    """
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            file_word = line.strip()
            if not case_sensitive:
                if word.lower() == file_word.lower():
                    return True
            else:
                if word == file_word:
                    return True
    return False


def word_has_character(word, character_list):
    """
    Check if any character in word exists in character_list.
    Returns True if found, otherwise False.
    """
    for ch in word:
        if ch in character_list:
            return True
    return False


def word_complexity(word):
    """
    Calculate complexity score (0–4).
    +1 for lowercase, +1 for uppercase, +1 for digits, +1 for special.
    """
    complexity = 0
    if word_has_character(word, LOWER):
        complexity += 1
    if word_has_character(word, UPPER):
        complexity += 1
    if word_has_character(word, DIGITS):
        complexity += 1
    if word_has_character(word, SPECIAL):
        complexity += 1
    return complexity


def password_strength(password, min_length=10, strong_length=16):
    """
    Determine password strength from 0–5 based on rules.
    Prints messages and returns integer score.
    """

    # Check dictionary
    if word_in_file(password, "wordlist.txt", case_sensitive=False):
        print("Password is a dictionary word and is not secure.")
        return 0

    # Check top password list
    if word_in_file(password, "toppasswords.txt", case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        return 0

    # Length check
    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1

    if len(password) >= strong_length:
        print("Password is long, length trumps complexity. This is a good password.")
        return 5

    # Complexity check
    complexity = word_complexity(password)
    score = 1 + complexity
    print(f"Password complexity score: {complexity}, overall strength: {score}")
    hint = password_hint(password)
    return score, hint


def main():
    """
    Main program loop.
    """
    print("=== Password Strength Checker ===")
    while True:
        pwd = input("Enter a password to test (or 'q' to quit): ")
        if pwd.lower() == "q":
            print("Exiting program. Stay secure!")
            break
        strength, message = password_strength(pwd)
        print(f"Final strength score: {strength}/5\n")
        if message:  # print hint or warning
            print(message)
        print()


# Required test runner
if __name__ == "__main__":
    main()