
import numpy as np, pandas as pd
from pathlib import Path
OUT = Path(__file__).parent
rng = np.random.default_rng(77)

n_users = 3000
signup = pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 120, n_users), unit="D")
users = pd.DataFrame({
    "user_id": range(1, n_users + 1),
    "signup_date": signup,
    "county": rng.choice(["Nairobi","Mombasa","Kisumu","Nakuru","Eldoret"], n_users),
    "acquisition_channel": rng.choice(["Referral","Social","Agent","Search"], n_users),
})

rows, txn_id = [], 1
cutoff = pd.Timestamp("2026-06-30")
lam_map  = {"Referral":9, "Social":5, "Agent":4, "Search":3}
base_map = {"Airtime":150, "Bill Pay":1800, "Send Money":700, "Merchant Pay":1200}
for uid, sdate, chan in zip(users.user_id, users.signup_date, users.acquisition_channel):
    for _ in range(rng.poisson(lam_map[chan])):
        tenure = int(rng.exponential(scale=25))
        tdate  = sdate + pd.Timedelta(days=tenure)
        if tdate > cutoff: continue
        product = rng.choice(["Airtime","Bill Pay","Send Money","Merchant Pay"], p=[0.3,0.2,0.35,0.15])
        amount  = round(rng.lognormal(np.log(base_map[product]), 0.7))
        status  = rng.choice(["success","failed"], p=[0.96,0.04])
        rows.append((txn_id, uid, tdate, product, amount, status)); txn_id += 1
txns = pd.DataFrame(rows, columns=["txn_id","user_id","txn_date","product","amount","status"])

experiment = pd.DataFrame({
    "user_id": range(1, n_users + 1),
    "group": rng.choice(["A","B"], n_users),
    "exposure_date": pd.to_datetime("2026-02-01") + pd.to_timedelta(rng.integers(0, 60, n_users), unit="D"),
})
is_b = experiment["group"] == "B"
experiment["converted"] = np.where(is_b, rng.random(n_users) < 0.14,
                                   rng.random(n_users) < 0.11).astype(int)

txns  = pd.concat([txns, txns.sample(40, random_state=1)], ignore_index=True)
txns.loc[txns.sample(25, random_state=2).index, "amount"] = np.nan
txns.loc[txns.sample(10, random_state=3).index, "amount"] *= -1
txns.loc[txns.sample(5,  random_state=4).index, "txn_date"] = pd.Timestamp("2030-01-01")
users.loc[users.sample(15, random_state=5).index, "county"] = "nairobi"

users.to_csv(OUT / "users.csv", index=False)
txns.to_csv(OUT / "transactions.csv", index=False)
experiment.to_csv(OUT / "experiment.csv", index=False)
print(f"users={len(users)}  txns={len(txns)}  experiment={len(experiment)}")
