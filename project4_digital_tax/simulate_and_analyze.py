"""Digital commerce tax compliance analysis using SIMULATED data only.
Idea: compare turnover seen on platforms/payment data with turnover declared to the tax authority.
Run: python simulate_and_analyze.py"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(11)
n = 1200
VAT = 0.15

sellers = pd.DataFrame({
    "seller_id": [f"S{i:04d}" for i in range(1, n + 1)],
    "channel": rng.choice(["Facebook", "Telegram", "TikTok", "Instagram", "Marketplace site"], n, p=[.3, .3, .15, .1, .15]),
    "sector": rng.choice(["Clothing", "Electronics", "Food", "Beauty", "Services"], n),
    "registered": rng.random(n) < 0.55,
})
size = rng.lognormal(mean=12.2, sigma=0.9, size=n)           # yearly platform-observed sales (birr)
sellers["observed_sales"] = size.round(0)
sellers["size_band"] = pd.qcut(size, 3, labels=["Small", "Medium", "Large"])

# Registered sellers declare part of their sales; unregistered declare nothing.
share = np.where(sellers.registered, rng.beta(5, 3, n), 0.0)
sellers["declared_sales"] = (sellers.observed_sales * share).round(0)
sellers["potential_vat"] = sellers.observed_sales * VAT
sellers["declared_vat"] = sellers.declared_sales * VAT
sellers["vat_gap"] = sellers.potential_vat - sellers.declared_vat

# Monthly trend of observed sales (growth + seasonality)
months = pd.period_range("2024-01", "2025-12", freq="M")
base = sellers.observed_sales.sum() / 24
trend = [base * (1 + 0.025 * i) * (1.2 if m.month in (9, 12) else 1) for i, m in enumerate(months)]
monthly = pd.Series(trend, index=months.astype(str))

# ---- Results ----
tot = sellers.potential_vat.sum()
print(f"Sellers: {n} | Registered: {sellers.registered.mean():.1%}")
print(f"Potential VAT on observed sales: {tot:,.0f} birr")
print(f"Declared VAT: {sellers.declared_vat.sum():,.0f} birr")
print(f"VAT gap: {sellers.vat_gap.sum():,.0f} birr ({sellers.vat_gap.sum() / tot:.1%})")
by_ch = sellers.groupby("channel").agg(sellers=("seller_id", "count"), registered_pct=("registered", "mean"),
                                       gap=("vat_gap", "sum")).sort_values("gap", ascending=False)
by_ch["registered_pct"] = (by_ch.registered_pct * 100).round(1)
print("\nGap by channel:\n", by_ch.round(0))
by_size = sellers.groupby("size_band", observed=True).vat_gap.sum()
print("\nShare of gap by size band:\n", (by_size / by_size.sum() * 100).round(1))

fig, ax = plt.subplots(1, 3, figsize=(15, 4.5))
(by_ch.gap / 1e6).plot.bar(ax=ax[0], color="#2b6cb0", rot=30); ax[0].set_title("VAT gap by channel (million birr)")
(by_size / by_size.sum() * 100).plot.bar(ax=ax[1], color="#c05621", rot=0); ax[1].set_title("Share of VAT gap by seller size (%)")
(monthly / 1e6).plot(ax=ax[2], color="#2b6cb0"); ax[2].set_title("Observed online sales (million birr)")
ax[2].set_xticks(range(0, 24, 3)); ax[2].tick_params(axis="x", rotation=45)
plt.tight_layout(); plt.savefig("digital_tax_gap.png", dpi=130)
sellers.to_csv("simulated_sellers.csv", index=False)
print("\nSaved digital_tax_gap.png and simulated_sellers.csv")
