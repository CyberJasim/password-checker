# Password Strength Checker with Data Breach Detection 🔐

A Python-based cybersecurity tool that checks password strength and detects whether a password has appeared in known data breaches using the Have I Been Pwned (HIBP) API.

## Features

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

```bash
pip install requests
```
## Run
```bash
python password_checker.py
```
# Technologies Used
- Python
- SHA-1 Hashing
- Have I Been Pwned API
- k-Anonymity

# Privacy & Security
Your actual password is never sent to the HIBP API. Only a partial SHA-1 hash is shared for breach lookup.

# Author
CyberJasim

⭐ If you find this project useful, consider giving it a star!
