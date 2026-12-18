# PassAudit – Password Auditing System

PassAudit is a command-line tool, written in Python, that registers test accounts, stores their passwords securely, and audits them for weak or risky passwords. It produces a timestamped audit report that summarises the security posture of all accounts.

> **Educational project.** PassAudit is built to demonstrate secure password storage and password auditing concepts. It is not intended to manage real credentials.

## Features

- **Secure storage:** passwords are never stored in plain text. Each account gets a unique random salt and is hashed with PBKDF2-HMAC-SHA256 (200,000 iterations).
- **Password policy checks:** minimum length, uppercase, lowercase, number and special character.
- **Risky pattern detection:** common passwords, repeated characters (`aaa`), sequences (`abc`, `123`), keyboard patterns (`qwerty`), and the username appearing inside the password.
- **Strength rating:** each password is rated Weak, Medium or Strong.
- **Audit against a wordlist:** stored hashes are tested against a list of commonly used passwords, the same way an attacker would try to crack them.
- **Audit reports:** a summary plus per-account findings, saved to the `reports/` folder.
- **Robust storage:** handles missing or corrupted data files, keeps a backup of a corrupted file, and writes safely so a crash can't leave a half-written file.
- **Hidden password entry:** passwords are not echoed to the screen while typing.

## Project structure

| File / folder | Purpose |
|---|---|
| `main.py` | Menu, account registration, viewing accounts, audit and report generation |
| `password_checker.py` | Password policy rules, pattern detection and strength rating |
| `hash_manager.py` | Salt generation, PBKDF2 hashing and password verification |
| `storage.py` | Loading and saving accounts as JSON |
| `analysis.py` | Reserved for extended analysis features |
| `test_passaudit.py` | Automated tests (pytest) |
| `data/` | Stores `accounts.json` (created automatically) |
| `reports/` | Stores generated audit reports (created automatically) |

## Requirements

- Python 3.8 or newer
- No third-party libraries are needed to run the program
- `pytest` is needed only to run the tests

## How to run

1. Open a terminal in the project folder.
2. Start the program:

   ```
   python3 main.py
   ```

   Run it in a real terminal. Hidden password entry does not work in some editor output panels.

3. Use the menu:

   ```
   ===== PASSAUDIT =====
   1. Add Test Account
   2. View Accounts
   3. Run Password Audit
   4. Exit
   ```

## Example usage

1. Choose **1** and add a few accounts with different password quality, for example:

   | Username | Password | Expected result |
   |---|---|---|
   | `alice` | `Str0ng!Pass#2026` | Strong |
   | `bob` | `abc123` | Weak |
   | `carol` | `Hello123` | Weak, common password |

2. Choose **2** to list the registered accounts.
3. Choose **3** to run the audit. The summary is printed and saved, for example to `reports/audit_2026-12-12_143000.txt`.

### Sample report

```
===== PASSAUDIT REPORT =====
Generated: 2026-12-12 14:30:00
Total accounts: 3
Non-compliant accounts: 2
Accounts using common passwords: 1
Strength breakdown: Strong: 1, Weak: 2
========================================

Username: bob
Department: Finance
Strength: Weak
Policy compliant: False
Policy failures:
  - Password must contain at least 8 characters
  - Missing uppercase letter
  - Missing special character
  - Contains a sequence (e.g. 'abc' or '123')
----------------------------------------
```

Replace this with your own output and screenshots.

## How it works

1. **Registration:** when an account is added, the password is checked against the policy, a random salt is generated, and the password is hashed. Only the salt, hash, department, strength and policy results are saved. The plain password is discarded.
2. **Audit:** because plain passwords are never stored, the audit uses the strength results saved at registration. It also hashes each entry in a list of common passwords with the account's salt and compares the result to the stored hash. A match means the account uses a commonly guessed password.
3. **Reporting:** results are summarised and written to a timestamped text file.

## Security design

| Decision | Reason |
|---|---|
| Unique random salt per account | Identical passwords produce different hashes, and precomputed (rainbow table) attacks don't work |
| PBKDF2 with 200,000 iterations | Makes every guess deliberately slow, which limits brute-force attacks |
| `hmac.compare_digest` | Constant-time comparison prevents timing attacks |
| `getpass` for input | The password is not shown on screen |
| Plain passwords never written to disk | A stolen `accounts.json` doesn't reveal passwords directly |

## Running the tests

```
pip3 install pytest
python3 -m pytest -v
```

The tests cover hashing, password checking, storage (using a temporary folder, so your real data is untouched) and the common-password audit helper.

## Limitations

- The common-password list is small (about 30 entries). A real audit would use a much larger wordlist.
- Variations of common passwords, such as `Password1!`, are not detected as common unless they appear in the list exactly.
- Data is stored in a local JSON file, with no encryption of the file itself and no access control.
- PBKDF2 is a sound choice for a learning project, but modern systems often prefer bcrypt, scrypt or Argon2.
- There is no login system, account deletion or password change feature.
- Audit results for strength reflect the password at registration time.

## Future improvements

- Load a large wordlist from a file such as `data/common_passwords.txt`
- Detect common passwords with simple variations (suffix digits or symbols, leetspeak)
- Export reports as CSV or HTML
- Add account deletion and password update
- Per-account recommendations in the report
- Switch to Argon2 or bcrypt

## Authors

Akshithaa A - 26MSDFR002
Ashritha - 26MSDFR050
Athira - 26MSDFR055
Charuhasini - 26MSDFR007
Mehek - 26MSDFR040
Yashashwini - 26MSDFR053

