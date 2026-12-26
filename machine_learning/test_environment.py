import numpy as np
import pandas as pd
import sklearn

print("FraudShield AI - Environment Check")
print("-----------------------------------")

data = {
    "transaction_id": [1, 2, 3, 4, 5],
    "amount": [100, 2500, 50, 10000, 500],
    "is_fraud": [0, 0, 0, 1, 0],
}

df = pd.DataFrame(data)

print("\nTransaction Dataset:")
print(df)

print("\nTotal transactions:", len(df))
print("Fraudulent transactions:", df["is_fraud"].sum())
print("Average transaction amount:", np.mean(df["amount"]))

# --- YOUR TURN (write these two lines) ---
# 1. Print the fraud rate as a percentage (hint: df["is_fraud"].sum() / len(df) * 100)
# 2. Print the largest transaction amount (hint: .max() works like .sum())
print("Fraud rate (%):", df["is_fraud"].sum() / len(df) * 100)
print("Largest transaction amount:", df["amount"].max())

print("\nLibrary versions:")
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Scikit-learn:", sklearn.__version__)