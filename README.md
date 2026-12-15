# Password Strength Checker

A simple Python tool that checks password strength and checks if your password was leaked in a data breach.

Features

**1. Strength Check**
- Minimum 8 characters
- At least one digit
- At least one uppercase letter
- At least one lowercase letter
- At least one special character

**2. Data Breach Check**
- Uses Have I Been Pwned API to check if password leaked before
- Uses k-Anonymity model - Your full password is never sent to the internet
- Only first 5 characters of SHA-1 hash are sent to API, rest is checked locally

# How It Works

1. Password is converted to SHA-1 hash
2. Only first 5 characters of hash are sent to Have I Been Pwned API
3. API returns list of leaked hashes starting with those 5 characters
4. Tool checks locally if your full hash is in that list

This keeps your password private and safe.

# Installation

``bash
pip install requests

# Run
python password_checker.py

Enter your password or type 'exit' to quit: MyNew@Pass123
Strong: Your password is secured!
NOT LEAKED - This password never leaked

# Tech Used
- Python
- Have I Been Pwned API
- SHA-1 Hashing
