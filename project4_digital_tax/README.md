# Project 4: Digital Commerce VAT Gap Analysis (Simulated Data)

**One-sentence summary:** I estimated how much VAT is potentially lost from social-media and online sellers by comparing observed online sales with sales declared to the tax authority.

## Problem
Many sellers trade on Facebook, Telegram, TikTok, Instagram and marketplace sites. Tax administrators need to know **how big the compliance gap is, where it is, and where to focus enforcement and registration campaigns**.

## Data
**Simulated only.** 1,200 sellers with channel, sector, size, registration status, platform-observed sales and declared sales. Created by `simulate_and_analyze.py`. No real taxpayer data is used, and you should never put real taxpayer data in a public portfolio.

## Method
1. Potential VAT = observed sales x 15%.
2. Registered sellers declare part of their sales; unregistered sellers declare none.
3. VAT gap = potential VAT - declared VAT.
4. Break the gap down by channel, seller size and month.

## Key findings (simulated numbers)
1. About 55% of sellers are registered, yet the estimated VAT gap is about **64%** of potential VAT.
2. **Large sellers (top third by sales) account for about 66% of the gap.** Enforcement should start with them.
3. Facebook and Telegram together hold the largest share of the gap because they have the most sellers.
4. Online sales grow over time with peaks in September and December (holiday seasons), so campaigns should happen before those months.

![Gap charts](digital_tax_gap.png)

## Recommendations
1. Prioritize registration and audit of **large online sellers**, which gives the best return per case.
2. Use payment and platform data matching to find unregistered sellers.
3. Run awareness campaigns on Facebook and Telegram before the September and December peaks.
4. Build a simple risk score (size, channel, registration status) to select cases.

## Limitations
- Simulated data: the real gap depends on actual compliance behavior and data access.
- Assumes all observed sales are taxable at 15%. Real analysis must handle exemptions, the turnover-tax threshold and returns.
- Platform data may include refunds, cancelled orders and non-business sales.

## Why this project matters
It combines data analysis with tax-administration knowledge, which very few candidates have.

## How to run
```bash
pip install pandas numpy matplotlib
python simulate_and_analyze.py
```
