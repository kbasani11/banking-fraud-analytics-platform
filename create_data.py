import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

random.seed(42)

transactions = []

for i in range(1, 501):
    amount = random.randint(10, 10000)
    transaction_type = random.choice(["ATM Withdrawal", "Online Transfer", "POS Purchase", "Wire Transfer"])
    location = random.choice(["New York", "Miami", "Chicago", "Dallas", "Los Angeles"])
    customer_age = random.randint(18, 75)
    account_age_days = random.randint(30, 3000)
    transaction_hour = random.randint(0, 23)

    fraud = 0

    if amount > 7500 and transaction_type in ["Wire Transfer", "Online Transfer"]:
        fraud = 1
    if transaction_hour < 5 and amount > 3000:
        fraud = 1
    if account_age_days < 180 and amount > 5000:
        fraud = 1

    transactions.append([
        i,
        f"CUST{random.randint(1000, 9999)}",
        amount,
        transaction_type,
        location,
        customer_age,
        account_age_days,
        transaction_hour,
        fraud
    ])

df = pd.DataFrame(
    transactions,
    columns=[
        "transaction_id",
        "customer_id",
        "amount",
        "transaction_type",
        "location",
        "customer_age",
        "account_age_days",
        "transaction_hour",
        "is_fraud"
    ]
)

df.to_csv("data/banking_transactions.csv", index=False)

print("Banking fraud dataset created successfully!")
print(df.head())