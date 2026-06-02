# wordlist.py
import os

WORDLIST_PATH = os.path.join(os.path.dirname(__file__), "data", "common_passwords.txt")

def load_wordlist():
    try:
        with open(WORDLIST_PATH, "r") as f:
            return set(line.strip().lower() for line in f)
    except FileNotFoundError:
        return set()

COMMON_PASSWORDS = load_wordlist()

def is_common_password(password):
    return password.lower() in COMMON_PASSWORDS

def download_wordlist():
    import requests
    url = ("https://raw.githubusercontent.com/danielmiessler/"
           "SecLists/master/Passwords/Common-Credentials/"
           "10-million-password-list-top-1000.txt")
    os.makedirs("data", exist_ok=True)
    r = requests.get(url)
    with open(WORDLIST_PATH, "w") as f:
        f.write(r.text)
    print("Wordlist downloaded!")