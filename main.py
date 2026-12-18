import os
import getpass
from datetime import datetime

from password_checker import check_password
from storage import load_accounts, save_accounts
from hash_manager import generate_salt, hash_password

REPORTS_DIR = "reports"

# Small wordlist of very common passwords to test against stored hashes
COMMON_PASSWORDS = [
    "123456", "password", "12345678", "qwerty", "abc123", "111111",
    "123456789", "letmein", "admin", "welcome", "iloveyou", "monkey",
    "password1", "admin123", "Password1", "Hello123", "Welcome1",
    "qwerty123", "passw0rd", "123123",
]


def add_account():
    accounts = load_accounts()

    print("\n--- ADD TEST ACCOUNT ---")

    username = input("Enter username: ").strip()
    if not username:
        print("Username cannot be empty!")
        return

    if username in accounts:
        print("Account already exists!")
        return

    password = getpass.getpass("Enter test password (hidden): ")
    if not password:
        print("Password cannot be empty!")
        return

    department = input("Enter department: ").strip() or "Unknown"

    # Check password policy
    strength, compliant, failures = check_password(password)

    # Extra check: username inside password
    if username.lower() in password.lower():
        failures = list(failures) + ["Password contains the username"]
        compliant = False

    # Generate salt and hash (the plain password is never stored)
    salt = generate_salt()
    hashed_password = hash_password(password, salt)

    accounts[username] = {
        "salt": salt,
        "password_hash": hashed_password,
        "department": department,
        "strength": strength,
        "compliant": compliant,
        "failures": failures,
    }

    save_accounts(accounts)

    print("\nAccount added successfully!")
    print("Strength:", strength)
    print("Policy compliant:", compliant)


def view_accounts():
    accounts = load_accounts()

    print("\n--- REGISTERED ACCOUNTS ---")

    if not accounts:
        print("No accounts found.")
        return

    for username, details in accounts.items():
        print("Username:  ", username)
        print("Department:", details.get("department", "Unknown"))
        print("Strength:  ", details.get("strength", "Unknown"))
        print("----------------------")


def find_common_password(details):
    """Hash each common password with the account's salt and compare."""
    salt = details.get("salt", "")
    stored_hash = details.get("password_hash", "")
    for candidate in COMMON_PASSWORDS:
        if hash_password(candidate, salt) == stored_hash:
            return candidate
    return None


def run_password_audit():
    accounts = load_accounts()

    print("\n--- PASSWORD AUDIT ---")

    if not accounts:
        print("No accounts available.")
        return

    lines = []
    total = len(accounts)
    non_compliant = 0
    common_count = 0
    strength_counts = {}

    for username, details in accounts.items():
        strength = details.get("strength", "Unknown")
        compliant = details.get("compliant", False)
        failures = details.get("failures", [])
        department = details.get("department", "Unknown")
        common = find_common_password(details)

        strength_counts[strength] = strength_counts.get(strength, 0) + 1
        if not compliant:
            non_compliant += 1
        if common:
            common_count += 1

        lines.append(f"Username: {username}")
        lines.append(f"Department: {department}")
        lines.append(f"Strength: {strength}")
        lines.append(f"Policy compliant: {compliant}")

        if failures:
            lines.append("Policy failures:")
            for failure in failures:
                lines.append(f"  - {failure}")
        else:
            lines.append("All password policies passed.")

        if common:
            lines.append("WARNING: Password matches a commonly used password!")
        lines.append("-" * 40)

    summary = [
        "===== PASSAUDIT REPORT =====",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total accounts: {total}",
        f"Non-compliant accounts: {non_compliant}",
        f"Accounts using common passwords: {common_count}",
        "Strength breakdown: "
        + ", ".join(f"{k}: {v}" for k, v in strength_counts.items()),
        "=" * 40,
        "",
    ]

    report_text = "\n".join(summary + lines)
    print(report_text)

    # Save report to file
    os.makedirs(REPORTS_DIR, exist_ok=True)
    filename = datetime.now().strftime("audit_%Y-%m-%d_%H%M%S.txt")
    path = os.path.join(REPORTS_DIR, filename)
    with open(path, "w") as f:
        f.write(report_text)

    print(f"\nReport saved to {path}")


def main():
    while True:
        print("\n===== PASSAUDIT =====")
        print("1. Add Test Account")
        print("2. View Accounts")
        print("3. Run Password Audit")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_account()
        elif choice == "2":
            view_accounts()
        elif choice == "3":
            run_password_audit()
        elif choice == "4":
            print("Exiting PassAudit...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()