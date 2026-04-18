import os
import hashlib
import secrets
import time
import re

USER_DB = "users.txt"


def validate_password(password):
    pattern = r'^(?=.*[0-9])(?=.*[!@#$%^&*(),.?":{}|<>]).{12,}$'
    return re.match(pattern, password)


def hash_password(password, salt=None):
    if not salt:
        salt = secrets.token_bytes(16)

    hashed = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        100000
    )
    return salt, hashed


def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if not validate_password(password):
        print("Weak password! Must be 12+ chars with number & symbol.")
        return

    salt, hashed = hash_password(password)

    with open(USER_DB, "ab") as f:
        f.write(username.encode() + b":" + salt + b":" + hashed + b"\n")

    print("User registered securely.")


def login():
    username = input("Username: ")
    password = input("Password: ")

    if not os.path.exists(USER_DB):
        print("No users found.")
        return

    with open(USER_DB, "rb") as f:
        for line in f:
            stored_user, salt, stored_hash = line.strip().split(b":")

            if stored_user.decode() == username:
                _, new_hash = hash_password(password, salt)

                if new_hash == stored_hash:
                    print("Login successful.")
                    return
                else:
                    print("Login failed.")
                    time.sleep(2)
                    return

    print("User not found.")
    time.sleep(2)


def main():
    choice = input("1. Register\n2. Login\nChoose: ")

    try:
        if choice == "1":
            register()
        elif choice == "2":
            login()
        else:
            print("Invalid option.")
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()