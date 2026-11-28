# Project 3: Customer Churn Analysis (Python)

**One-sentence summary:** I analyzed 5,000 subscription customers to find why they leave, built a prediction model, and recommended actions that reduce churn.

## Problem
About one in three customers cancels. Management wants to know **who leaves, why, and what to do about it**.

## Data
Simulated dataset of 5,000 customers (`customers.csv`, created by `generate_data.py`): region, plan, contract type, tenure, support tickets, late payments, logins, monthly charge (birr), and whether the customer churned. No real data.

## Tools
Python, pandas, matplotlib, scikit-learn (logistic regression).

## Process
1. **Clean:** checked missing values and duplicate IDs (none found).
2. **Explore:** compared churn rates by contract, plan, region, tenure, late payments, support tickets.
3. **Model:** logistic regression with a 75/25 train/test split. AUC = 0.70.
4. **Interpret:** ranked the factors that increase or reduce churn.
5. **Recommend:** actions linked to the biggest drivers.

## Key findings (from the simulated data)
1. **Overall churn is 32.3%.**
2. **Contract type matters most:** monthly customers churn at 37.4% vs 20.8% for annual (16.6 points higher).
3. **New customers are most at risk.** Longer tenure is the strongest factor that reduces churn.
4. **Warning signs:** late payments and support tickets both raise churn risk.
5. **Churn costs about 813,000 birr per month** in lost subscription revenue.

![Churn drivers](churn_drivers.png)
![Model drivers](model_drivers.png)

## Recommendations
1. **Move monthly customers to annual plans** with a small discount. This targets the biggest gap.
2. **Create a first-year onboarding program** (call at month 1, 3 and 6) because early tenure is the highest risk.
3. **Flag customers with 2+ late payments or 3+ support tickets** for a proactive retention call.
4. Test each action on a small group first and measure the churn change.

## Limitations (always mention these in interviews)
- The model has moderate accuracy (AUC 0.70): it catches only about 24% of churners at a 0.5 threshold. Lowering the threshold would catch more.
- Data is simulated, so the exact numbers are illustrative. The method is what matters.
- Plan, charge and region are related, so single coefficients should be read with care.

## How to run
```bash
pip install pandas numpy matplotlib scikit-learn
python generate_data.py
python churn_analysis.py
```

## If you use your Fit.ly work
Replace `customers.csv` with the public or approved data, update the findings with your real numbers, and keep the same structure.
