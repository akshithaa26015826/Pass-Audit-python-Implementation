
import pandas as pd
import matplotlib.pyplot as plt
import os


def create_visualizations():

    # Load CSV audit data
    file_path = "reports/accounts_audit.csv"

    if not os.path.exists(file_path):
        print("CSV file not found! Run analysis.py first.")
        return

    df = pd.read_csv(file_path)

    if df.empty:
        print("No account data available for visualization.")
        return

    # Create reports folder
    os.makedirs("reports", exist_ok=True)

    print("\n===== PASSAUDIT VISUALIZATION =====")

    # 1. Password Strength Chart
    if "strength" in df.columns:
        strength_counts = df["strength"].value_counts()

        strength_counts.plot(kind="bar", title="Password Strength Distribution")
        plt.xlabel("Password Strength")
        plt.ylabel("Number of Accounts")
        plt.tight_layout()
        plt.savefig("reports/password_strength.png")
        plt.close()

        print("Password strength chart saved.")

    # 2. Policy Compliance Chart
    if "compliant" in df.columns:
        compliance_counts = (
            df["compliant"]
            .astype(str)
            .str.lower()
            .map({"true": "Compliant", "false": "Non-Compliant"})
            .value_counts()
        )

        compliance_counts.plot(
            kind="pie",
            autopct="%1.1f%%",
            title="Policy Compliance"
        )
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig("reports/policy_compliance.png")
        plt.close()

        print("Policy compliance chart saved.")

    # 3. Department-wise Chart
    if "department" in df.columns:
        department_counts = df["department"].value_counts()

        department_counts.plot(
            kind="bar",
            title="Department-wise Account Distribution"
        )
        plt.xlabel("Department")
        plt.ylabel("Number of Accounts")
        plt.tight_layout()
        plt.savefig("reports/department_distribution.png")
        plt.close()

        print("Department chart saved.")

    # 4. Final Audit Report
    total = len(df)

    if "compliant" in df.columns:
        compliant = (
            df["compliant"].astype(str).str.lower() == "true"
        ).sum()
        non_compliant = total - compliant
    else:
        compliant = 0
        non_compliant = 0

    if "strength" in df.columns:
        strength_summary = df["strength"].value_counts().to_string()
    else:
        strength_summary = "Unavailable"

    report = f"""
========================================
          PASSAUDIT FINAL REPORT
========================================

Total Accounts Audited: {total}

Compliant Accounts: {compliant}

Non-Compliant Accounts: {non_compliant}

Password Strength Distribution:

{strength_summary}

========================================
          END OF AUDIT REPORT
========================================
"""

    with open("reports/final_audit_report.txt", "w") as file:
        file.write(report)

    print("\nFinal audit report saved.")
    print("\nAll visualizations and reports created successfully!")


if __name__ == "__main__":
    create_visualizations()
