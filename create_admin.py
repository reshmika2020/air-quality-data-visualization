"""Create your own admin account from the command prompt.

Run:   python create_admin.py
"""
import getpass

from werkzeug.security import generate_password_hash

import db


def ask(text):
    value = input(text).strip()
    while not value:
        value = input("This cannot be empty. " + text).strip()
    return value


def main():
    print("=== Create Admin Account ===")
    try:
        db.init_db()
    except Exception as e:
        print("\nCould not connect to the database:", e)
        print("Check MySQL is running and the password in config.py is correct.")
        print("Or set DB_TYPE = 'sqlite' in config.py to test without MySQL.")
        return

    name = ask("Admin name     : ")
    email = ask("Admin email    : ").lower()
    if "@" not in email:
        print("Enter a valid email.")
        return

    existing = db.get_user_by_email(email)
    if existing:
        if existing["role"] == "admin":
            print("This email is already an admin.")
            return
        answer = input("This email is already a user. Make it admin? (y/n): ").strip().lower()
        if answer == "y":
            db.set_role(existing["id"], "admin")
            print("Done. That user is now an admin.")
        return

    password = getpass.getpass("Admin password (min 6 characters, hidden): ")
    if len(password) < 6:
        print("Password must be at least 6 characters.")
        return
    if password != getpass.getpass("Confirm password: "):
        print("Passwords do not match.")
        return

    db.create_user(name, email, generate_password_hash(password), "admin")
    print(f"\nAdmin created: {email}")
    print("Now run:  python app.py   and login at http://127.0.0.1:5000")


if __name__ == "__main__":
    main()
