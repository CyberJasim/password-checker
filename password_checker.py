import string
import hashlib
import requests

def check_pwned(password):
    sha1_hash = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    try:
        response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
    except:
        return "Could not check leak - No Internet"

    for line in response.text.splitlines():
        hash_part, count = line.split(':')
        if hash_part == suffix:
            return f"LEAKED! This password leaked {count} times in data breaches!"
    
    return "NOT LEAKED - This password never leaked"

def check_password_strength(password):
    if len(password) < 8: 
        return "Weak: password must be at least 8 chars"

    if not any(char.isdigit() for char in password):
        return "Weak: password must contain a digit"

    if not any(char.isupper() for char in password):
        return "Weak: password must contain an upper char"

    if not any(char.islower() for char in password):
        return "Weak: password must contain a lower char"

    if not any(char in string.punctuation for char in password):
        return "Medium: password must contain a special char"

    return "Strong: Your password is secured!"

def password_checker():
    print("Welcome to the password strength checker")

    while True:
        password = input("Enter your password or type 'exit' to quit: ")

        if password.lower() == 'exit':
            print("Thank you for using this tool")
            break

        result = check_password_strength(password)
        print(result)

        leak_result = check_pwned(password)
        print(leak_result)
        print("----------------------------------")

if __name__ == "__main__":
    password_checker()
