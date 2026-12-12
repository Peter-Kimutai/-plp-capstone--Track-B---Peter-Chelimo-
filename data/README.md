[generate_data.py](https://github.com/user-attachments/files/36261374/generate_data.py)# Data — PesaPap (synthetic)

## Source
PesaPap extended generator at `data/generator.py`. Seeded with
`numpy.random.default_rng(77)` — identical outputs every run.

## The Generator Script
import numpy as np, pandas as pd

rng = np.random.default_rng(77)

users = pd.DataFrame({
    "user_id": range(1, 3001),
    "signup_date": (pd.to_datetime("2026-01-01")
                    + pd.to_timedelta(rng.integers(0, 120, 3000), unit="D"))
                   .strftime("%Y-%m-%d"),
    "county": rng.choice(["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"], 3000),
    "acquisition_channel": rng.choice(["Referral", "Social", "Agent", "Search"],
                                      3000),
})

m = 12000
txns = pd.DataFrame({
    "txn_id": range(1, m + 1),
    "user_id": rng.integers(1, 3001, m),
    "txn_date": (pd.to_datetime("2026-01-15")
                 + pd.to_timedelta(rng.integers(0, 150, m), unit="D"))
                .strftime("%Y-%m-%d"),
    "product": rng.choice(["Airtime", "Bill Pay", "Send Money", "Merchant Pay"], m,
                          p=[0.3, 0.2, 0.35, 0.15]),
    "amount": rng.lognormal(6.8, 0.9, m).round(0),
})

experiment = pd.DataFrame({"user_id": range(1, 3001),
                           "group": rng.choice(["A", "B"], 3000)})

is_b = experiment["group"] == "B"
experiment["converted"] = np.where(is_b, rng.random(3000) < 0.14,
                                   rng.random(3000) < 0.11).astype(int)

users.to_csv("users.csv", index=False)
txns.to_csv("transactions.csv", index=False)
experiment.to_csv("experiment.csv", index=False)generate_data.py…]()

## Licence
Synthetic data for this capstone. No third-party licence. Date accessed: <12/12/2026>.

## Files & grain
| File | Grain | Key fields | Join key |
|---|---|---|---|
| users.csv | 1 / user | user_id, signup_date, county, acquisition_channel | user_id |
| transactions.csv | 1 / txn | txn_id, user_id, txn_date, product, amount, status | user_id |
| experiment.csv | 1 / user | user_id, group, exposure_date, converted | user_id |

## Ethics & Privacy Statement (Section 3.23)
- Personal/sensitive fields: `user_id` (pseudonymous surrogate key); `county`
  (broad quasi-identifier, 5 categories); `amount`, `product` (financial behaviour).
- Removed/pseudonymised: data is synthetic — no real individuals, no names,
  phones or NIDA numbers. `user_id` is a surrogate, not a direct identifier.
- Published outputs avoid identification: every chart/table aggregates to
  channel, county, product, cohort-month or group level with counts >= 10.
  No row-level user records appear in dashboard, Excel, slides or PDF.
- If real data: hash direct identifiers with a salt, hold mapping separately,
  coarsen geography, suppress cells < 10.

