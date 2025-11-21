# I added a global variable to count attempts
LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS=["0","1","2","3","4","5","6","7","8","9"]
SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", """, """, ",", ".", "<", ">", "?", "/", "`", "~"]

def word_in_file(word, filename, case_sensitive=False):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                content = line.strip()
                if case_sensitive:
                    if word == content:
                        return True
                else:
                    if word.lower() == content.lower():
                        return True
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
    return False

def word_has_character(word, character_list):
    for char in word:
        if char in character_list:
            return True
    return False

def word_complexity (word):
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
    if word_in_file(password, "wordlist.txt", case_sensitive=False):
        print("Password is a dictionary word and is not secure.")
        return 0    
    
    try:
        with open("toppasswords.txt", 'r', encoding='utf-8') as file:
            password_list = [line.strip() for line in file]
    except FileNotFoundError:
        print("Password list file not found.")
        password_list = []

    if password in password_list or password.lower() in password_list:
        print("Password is too common or found in password list.")
        return 0

    length = len(password)
    if length < min_length:
        print(f"Password is too short. Minimum length is {min_length}.")
        return 1

    complexity = word_complexity(password)

    if complexity == 1:
        print("Password has very low complexity.")
        return 2
    elif complexity == 2:
        print("Password has moderate complexity.")
        return 3
    elif complexity == 3:
        if length >= strong_length:
            print("Password is strong and long.")
            return 5
        else:
            print("Password is strong but could be longer.")
            return 4
    elif complexity == 4:
        print("Password has excellent complexity.")
        return 5
    else:
        print("Password lacks complexity.")
        return 2

attempts = 0
def main(): 
    global attempts
    while True:
        password = input("Enter a password to test (or 'q' to quit): ")
        if password.lower() == 'q':
            print("Exiting password tester. You made", attempts, "attempts.")
            break
        attempts += 1
        strength = password_strength(password)
        print(f"Password strength score: {strength}/5")

if __name__ == "__main__":
    main()