import re

MIN_LENGTH = 8
STRONG_LENGTH = 12

# Lowercase for case-insensitive matching
COMMON_PASSWORDS = {
    "123456", "password", "12345678", "qwerty", "abc123", "111111",
    "123456789", "letmein", "admin", "welcome", "iloveyou", "monkey",
    "password1", "admin123", "hello123", "welcome1", "qwerty123",
    "passw0rd", "123123", "dragon", "football", "sunshine", "princess",
    "login", "master", "shadow", "trustno1", "000000", "1q2w3e4r",
}

KEYBOARD_PATTERNS = ["qwerty", "asdfgh", "zxcvbn", "qazwsx", "1q2w3e"]


def has_repeated_chars(password, run_length=3):
    """True if the same character appears run_length+ times in a row (e.g. 'aaa')."""
    return re.search(r"(.)\1{%d,}" % (run_length - 1), password) is not None


def has_sequence(password, run_length=3):
    """True if there are run_length+ consecutive ascending or descending
    letters/digits (e.g. 'abc', '123', '321', 'cba')."""
    text = password.lower()
    for i in range(len(text) - run_length + 1):
        chunk = text[i:i + run_length]
        if not chunk.isalnum():
            continue
        codes = [ord(c) for c in chunk]
        diffs = {codes[j + 1] - codes[j] for j in range(run_length - 1)}
        if diffs == {1} or diffs == {-1}:
            return True
    return False


def has_keyboard_pattern(password):
    text = password.lower()
    return any(pattern in text for pattern in KEYBOARD_PATTERNS)


def check_password(password):
    """Return (strength, compliant, failures).

    strength  : "Weak", "Medium" or "Strong"
    compliant : True if no policy failures or risky patterns were found
    failures  : list of human-readable problems
    """
    failures = []

    # ---- Policy rules ----
    if len(password) < MIN_LENGTH:
        failures.append(f"Password must contain at least {MIN_LENGTH} characters")

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() and not c.isspace() for c in password)

    if not has_upper:
        failures.append("Missing uppercase letter")
    if not has_lower:
        failures.append("Missing lowercase letter")
    if not has_digit:
        failures.append("Missing number")
    if not has_special:
        failures.append("Missing special character")

    # ---- Risky patterns ----
    is_common = password.lower() in COMMON_PASSWORDS
    pattern_issues = 0

    if is_common:
        failures.append("Password is a commonly used password")
    if has_repeated_chars(password):
        failures.append("Contains repeated characters (e.g. 'aaa')")
        pattern_issues += 1
    if has_sequence(password):
        failures.append("Contains a sequence (e.g. 'abc' or '123')")
        pattern_issues += 1
    if has_keyboard_pattern(password):
        failures.append("Contains a keyboard pattern (e.g. 'qwerty')")
        pattern_issues += 1
    if password.strip() != password or password.isspace():
        failures.append("Password starts/ends with a space or is only spaces")

    # ---- Scoring ----
    score = sum([has_upper, has_lower, has_digit, has_special])  # 0-4
    if len(password) >= MIN_LENGTH:
        score += 1
    if len(password) >= STRONG_LENGTH:
        score += 1
    score -= pattern_issues                                      # penalties

    if is_common or score <= 3:
        strength = "Weak"
    elif score == 4 or len(password) < STRONG_LENGTH:
        strength = "Medium"
    else:
        strength = "Strong"

    compliant = len(failures) == 0

    return strength, compliant, failures


if __name__ == "__main__":
    # Runs only when you execute: python3 password_checker.py
    tests = [
        "abc123",
        "Hello123",
        "Password1!",
        "Aa1!aaaa",
        "Tr1cky!Pw",
        "Str0ng!Pass#2026",
    ]
    for pw in tests:
        strength, compliant, failures = check_password(pw)
        print(f"\n{pw}  ->  {strength}, compliant={compliant}")
        for f in failures:
            print("   -", f)