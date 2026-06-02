import pandas as pd
import numpy as np

# --- Fictional DataFrame ---
np.random.seed(42)
df = pd.DataFrame({
    "customer_id": range(1, 101),
    "total_spend_2025": np.random.exponential(scale=300, size=100).round(2)
})

# --- Calculate percentile cutoffs ---
low_cutoff  = df["total_spend_2025"].quantile(0.20)  # bottom 20%
high_cutoff = df["total_spend_2025"].quantile(0.80)  # top 20%

# --- Assign segments ---
def assign_segment(spend):
    if spend <= low_cutoff:
        return "low"
    elif spend >= high_cutoff:
        return "high"
    else:
        return "mid"

df["segment"] = df["total_spend_2025"].apply(assign_segment)

# --- Verify ---
print(df.head(10))
print("\nSegment counts:")
print(df["segment"].value_counts())
print(f"\nThresholds → low ≤ {low_cutoff:.2f} | high ≥ {high_cutoff:.2f}")

import pandas as pd

test_customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "total_spend_2025": [50, 100, 150, 200, 300, 400, 500, 800, 1200, 5000],
})