import pandas as pd

d = pd.read_csv("data/clean/deliveries_clean.csv")
m = pd.read_csv("data/clean/matches_clean.csv")

# 1. Innings totals from ball-by-ball data (no super overs)
totals = (d[d["innings"] <= 2]
          .groupby(["match_no", "innings"])["total_runs"]
          .sum()
          .unstack())
totals.columns = ["ball_total_1", "ball_total_2"]

# 2. Join with the match file
check = m[["match_id", "first_ings_score", "second_ings_score"]].merge(
    totals, left_on="match_id", right_index=True).dropna()

# 3. Find the differences
check["diff_1"] = check["ball_total_1"] - check["first_ings_score"]
check["diff_2"] = check["ball_total_2"] - check["second_ings_score"]
bad = check[(check["diff_1"] != 0) | (check["diff_2"] != 0)]

bad.to_csv("data/clean/total_mismatches.csv", index=False)

print("Compared:", len(check))
print("Mismatched:", len(bad))
print(bad.head(10).to_string(index=False))