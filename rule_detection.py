
import pandas as pd


def detect_suspicious_accounts(df):

    results = df.copy()

    # Calculate risk indicators
    results["Incoming_Flag"] = (
        results["Incoming_Transactions"] >= 8
    ).astype(int)

    results["Outgoing_Flag"] = (
        results["Outgoing_Transactions"] >= 6
    ).astype(int)

    results["Sender_Flag"] = (
        results["Unique_Senders"] >= 7
    ).astype(int)

    results["Withdrawal_Flag"] = (
        results["Withdrawal_Time_Minutes"] <= 30
    ).astype(int)

    # Calculate total risk score
    results["Risk_Score"] = (
        results["Incoming_Flag"]
        + results["Outgoing_Flag"]
        + results["Sender_Flag"]
        + results["Withdrawal_Flag"]
    )

    # Assign risk category
    def classify_risk(score):
        if score >= 3:
            return "High Risk"
        elif score >= 1:
            return "Medium Risk"
        else:
            return "Low Risk"

    results["Risk_Level"] = results["Risk_Score"].apply(
        classify_risk
    )

    # Rule-based detection
    results["Rule_Flag"] = (
        (results["Incoming_Transactions"] >= 12) &
        (results["Unique_Senders"] >= 10) &
        (results["Withdrawal_Time_Minutes"] <= 15)
    )

    results["Rule_Result"] = results["Rule_Flag"].map({
        True: "Suspicious",
        False: "Normal"
    })

    return results
