import string
import hashlib
import requests
from getpass import getpass


def check_pwned(password):
    sha1_hash = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(
            url,
            headers={"Add-Padding": "true"},
            timeout=10
        )

        response.raise_for_status()

    except requests.RequestException:
        return "Could not check leak - Check your internet connection."

    for line in response.text.splitlines():
        hash_part, count = line.split(":", 1)

        if hash_part == suffix:
            return (
                f"LEAKED! This password appeared "
                f"{count} times in data breaches!"
            )

    return "NOT FOUND - No match in the breach database."


def check_password_strength(password):

    if len(password) < 8:
        return "Weak: Password must be at least 8 characters."

    if not any(char.isdigit() for char in password):
        return "Weak: Password must contain a digit."

    if not any(char.isupper() for char in password):
        return "Weak: Password must contain an uppercase letter."

    if not any(char.islower() for char in password):
        return "Weak: Password must contain a lowercase letter."

    if not any(char in string.punctuation for char in password):
        return "Medium: Password must contain a special character."

    return "Strong: Password meets all strength requirements!"


def password_checker():

    print("===================================")
    print("  PASSWORD STRENGTH CHECKER")
    print("===================================")

    while True:

        password = getpass(
            "Enter your password or type 'exit' to quit: "
        )

        if password.lower() == "exit":
            print("Thank you for using this tool!")
            break

        if not password:
            print("Please enter a password.")
            continue

        print("\n--- PASSWORD STRENGTH ---")

        result = check_password_strength(password)
        print(result)

        print("\n--- DATA BREACH CHECK ---")

        leak_result = check_pwned(password)
        print(leak_result)

        print("-----------------------------------")


if __name__ == "__main__":
    password_checker()
