"""Generates a SIMULATED subscription customer dataset (no real data)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(7)
n = 5000
df = pd.DataFrame({
    "customer_id": [f"C{i:05d}" for i in range(1, n + 1)],
    "region": rng.choice(["Addis Ababa", "Oromia", "Amhara", "Sidama", "Tigray"], n, p=[.4, .25, .15, .1, .1]),
    "plan": rng.choice(["Basic", "Standard", "Premium"], n, p=[.5, .35, .15]),
    "contract": rng.choice(["Monthly", "Annual"], n, p=[.7, .3]),
    "tenure_months": rng.integers(1, 61, n),
    "support_tickets": rng.poisson(1.5, n),
    "late_payments": rng.poisson(0.6, n),
    "logins_per_month": rng.poisson(14, n),
})
price = df["plan"].map({"Basic": 300, "Standard": 550, "Premium": 900})
df["monthly_charge"] = (price * rng.uniform(0.9, 1.1, n)).round(0)
# churn probability driven by realistic factors
z = (-1.0 + 0.9 * (df.contract == "Monthly") - 0.03 * df.tenure_months
     + 0.25 * df.support_tickets + 0.35 * df.late_payments
     - 0.04 * df.logins_per_month + 0.0008 * df.monthly_charge)
p = 1 / (1 + np.exp(-z))
df["churned"] = (rng.random(n) < p).astype(int)
df.to_csv("customers.csv", index=False)
print(df.shape, "churn rate:", round(df.churned.mean() * 100, 1), "%")
