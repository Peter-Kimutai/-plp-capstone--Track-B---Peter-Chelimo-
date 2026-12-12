
import pandas as pd

def clean_pesapap(users, txns, experiment):
    log = []
    def note(step, before, after, detail):
        log.append({"step": step, "rows_before": before, "rows_after": after, "detail": detail})

    n0 = len(users); users = users.copy()
    users["signup_date"] = pd.to_datetime(users["signup_date"], errors="coerce")
    users["county"] = users["county"].str.strip().str.title()
    users = users.drop_duplicates("user_id").dropna(subset=["signup_date"])
    note("users: dedupe, parse dates, title-case county", n0, len(users),
         "Removed duplicate user_ids and unparseable signup dates; normalised county casing.")

    n0 = len(txns); txns = txns.copy()
    txns["txn_date"] = pd.to_datetime(txns["txn_date"], errors="coerce")
    txns = txns.drop_duplicates("txn_id").dropna(subset=["amount","txn_date"])
    txns = txns[txns["amount"] > 0]
    txns = txns[txns["txn_date"] <= pd.Timestamp("2026-06-30")]
    txns = txns[txns["user_id"].isin(users["user_id"])]
    txns = txns.merge(users[["user_id","signup_date"]], on="user_id", how="left")
    txns = txns[txns["txn_date"] >= txns["signup_date"]].drop(columns="signup_date")
    note("transactions: dedupe/null/negative/future/orphan/before-signup", n0, len(txns),
         "Removed duplicate txn_ids, null amounts/dates, non-positive amounts, future-dated txns, "
         "orphan user_ids, and txns before signup.")

    n0 = len(experiment); experiment = experiment.copy()
    experiment["exposure_date"] = pd.to_datetime(experiment["exposure_date"], errors="coerce")
    experiment = experiment.drop_duplicates("user_id").dropna(subset=["exposure_date","group"])
    experiment = experiment[experiment["user_id"].isin(users["user_id"])]
    note("experiment: dedupe + orphan removal", n0, len(experiment),
         "One row per user, exposure_date parsed, users not in users table removed.")

    return users.reset_index(drop=True), txns.reset_index(drop=True), \
           experiment.reset_index(drop=True), pd.DataFrame(log)
