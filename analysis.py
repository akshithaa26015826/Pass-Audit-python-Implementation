
import pandas as pd
import json
import os


def analyse_accounts():

    file_path = "data/accounts.json"

    # Check whether account file exists
    if not os.path.exists(file_path):
        print("No account data found!")
        return

    # Load account information
    try:
        with open(file_path, "r") as file:
            accounts = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Unable to read account data!")
        return

    if not isinstance(accounts, dict) or not accounts:
        print("No accounts available for analysis.")
        return

    # Convert account data into a DataFrame
    df = pd.DataFrame.from_dict(accounts, orient="index")

    print("\n===== PASSAUDIT ANALYSIS =====")

    # Total accounts
    total = len(df)
    print("\nTotal Accounts:", total)

    # Password strength distribution
    if "strength" in df.columns:
        print("\nPassword Strength Distribution:")
        print(df["strength"].value_counts())
    else:
        print("\nPassword strength information unavailable.")

    # Policy compliance
    if "compliant" in df.columns:
        compliant = df["compliant"].eq(True).sum()
        non_compliant = total - compliant

        print("\nPolicy Compliance:")
        print("Compliant Accounts:", compliant)
        print("Non-Compliant Accounts:", non_compliant)
    else:
        print("\nPolicy compliance information unavailable.")

    # Department-wise analysis
    if "department" in df.columns:
        print("\nDepartment-wise Account Distribution:")
        print(df["department"].value_counts())

    # Password policy failures
    if "failures" in df.columns:
        failures = []

        for items in df["failures"].dropna():
            if isinstance(items, list):
                failures.extend(items)

        print("\nMost Common Policy Failures:")
        if failures:
            print(pd.Series(failures).value_counts())
        else:
            print("No policy failures recorded.")

    # Export account data to CSV
    os.makedirs("reports", exist_ok=True)

    csv_path = "reports/accounts_audit.csv"
    df.to_csv(csv_path, index_label="username")

    print("\nCSV report saved successfully:", csv_path)


if __name__ == "__main__":
    analyse_accounts()
