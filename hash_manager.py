import hashlib
import hmac
import secrets

ITERATIONS = 200_000


def generate_salt():
    """Return a random 16-byte salt as a hex string."""
    return secrets.token_hex(16)


def hash_password(password, salt):
    """Hash a password with PBKDF2-HMAC-SHA256 and return a hex string."""
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        ITERATIONS,
    ).hex()


def verify_password(password, salt, stored_hash):
    """Return True if the password matches the stored hash."""
    return hmac.compare_digest(hash_password(password, salt), stored_hash)


if __name__ == "__main__":
    # Runs only when you execute: python3 hash_manager.py
    test_password = "Hello123"
    salt = generate_salt()
    hashed = hash_password(test_password, salt)

    print("Original password:", test_password)
    print("Salt:", salt)
    print("PBKDF2 Hash:", hashed)
    print("Correct password:", verify_password(test_password, salt, hashed))
    print("Wrong password:", verify_password("WrongPass", salt, hashed))