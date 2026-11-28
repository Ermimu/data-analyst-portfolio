"""Customer churn analysis: clean, explore, model, recommend.
Run: python generate_data.py && python churn_analysis.py"""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, classification_report

df = pd.read_csv("customers.csv")

# 1. CLEAN ---------------------------------------------------------------
print("Rows:", len(df), "| Missing values:", int(df.isna().sum().sum()),
      "| Duplicate IDs:", int(df.customer_id.duplicated().sum()))
df = df.drop_duplicates("customer_id").dropna()

# 2. EXPLORE -------------------------------------------------------------
overall = df.churned.mean()
print(f"\nOverall churn rate: {overall:.1%}")
for col in ["contract", "plan", "region"]:
    print(f"\nChurn by {col}:\n", (df.groupby(col).churned.mean() * 100).round(1).sort_values(ascending=False))

df["tenure_band"] = pd.cut(df.tenure_months, [0, 12, 24, 48, 60], labels=["0-12", "13-24", "25-48", "49-60"])
by_tenure = df.groupby("tenure_band", observed=True).churned.mean() * 100
by_late = df.groupby(df.late_payments.clip(upper=3)).churned.mean() * 100
by_tick = df.groupby(df.support_tickets.clip(upper=5)).churned.mean() * 100

fig, ax = plt.subplots(2, 2, figsize=(11, 8))
(df.groupby("contract").churned.mean() * 100).plot.bar(ax=ax[0, 0], color="#2b6cb0", rot=0)
ax[0, 0].set_title("Churn % by contract type")
by_tenure.plot.bar(ax=ax[0, 1], color="#2b6cb0", rot=0); ax[0, 1].set_title("Churn % by tenure (months)")
by_late.plot.bar(ax=ax[1, 0], color="#c05621", rot=0); ax[1, 0].set_title("Churn % by late payments (3 = 3+)")
by_tick.plot.bar(ax=ax[1, 1], color="#c05621", rot=0); ax[1, 1].set_title("Churn % by support tickets (5 = 5+)")
for a in ax.flat: a.set_ylabel("Churn %"); a.axhline(overall * 100, ls="--", c="gray", lw=1)
plt.tight_layout(); plt.savefig("churn_drivers.png", dpi=130); plt.close()

# 3. MODEL ---------------------------------------------------------------
X = pd.get_dummies(df.drop(columns=["customer_id", "churned", "tenure_band"]), drop_first=True)
y = df.churned
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=1, stratify=y)
mu, sd = Xtr.mean(), Xtr.std().replace(0, 1)
model = LogisticRegression(max_iter=1000).fit((Xtr - mu) / sd, ytr)
proba = model.predict_proba((Xte - mu) / sd)[:, 1]
print("\nModel AUC:", round(roc_auc_score(yte, proba), 3))
print(classification_report(yte, (proba > 0.5).astype(int), digits=2))

coef = pd.Series(model.coef_[0], index=X.columns).sort_values()
print("Strongest drivers (standardized coefficients):\n", coef.round(2).tail(5), "\n", coef.round(2).head(5))
coef.plot.barh(figsize=(8, 6), color=np.where(coef > 0, "#c05621", "#2b6cb0"))
plt.title("What increases (right) or reduces (left) churn"); plt.tight_layout()
plt.savefig("model_drivers.png", dpi=130); plt.close()

# 4. BUSINESS IMPACT -----------------------------------------------------
monthly = df.contract.eq("Monthly")
gap = df[monthly].churned.mean() - df[~monthly].churned.mean()
lost = df[(df.churned == 1)].monthly_charge.sum()
print(f"\nMonthly contracts churn {gap:.1%} points more than annual contracts.")
print(f"Revenue lost per month from churned customers: {lost:,.0f} birr")
print("Saved: churn_drivers.png, model_drivers.png")
