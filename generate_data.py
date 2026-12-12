
import pandas as pd
import random
import os

random.seed(42)

accounts = []

for i in range(1, 201):

    incoming = random.randint(1, 25)
    outgoing = random.randint(1, 23)
    senders = random.randint(1, 22)
    withdrawal_time = random.randint(1, 180)

    # Create a mixed risk score
    score = 0

    if incoming >= 12:
        score += 1
    if senders >= 10:
        score += 1
    if withdrawal_time <= 30:
        score += 1
    if outgoing >= 10:
        score += 1

    # Add some randomness to the labels
    if random.random() < 0.10:
        label = random.choice(["Normal", "Suspicious"])
    else:
        label = "Suspicious" if score >= 2 else "Normal"

    accounts.append({
        "Account_ID": f"ACC{i:03d}",
        "Incoming_Transactions": incoming,
        "Outgoing_Transactions": outgoing,
        "Unique_Senders": senders,
        "Withdrawal_Time_Minutes": withdrawal_time,
        "Total_Incoming": random.randint(1000, 50000),
        "Total_Outgoing": random.randint(500, 45000),
        "Label": label
    })

df = pd.DataFrame(accounts)

os.makedirs("data", exist_ok=True)
df.to_csv("data/transactions.csv", index=False)

print("Synthetic data generated successfully!")
print(df["Label"].value_counts())
