import pandas as pd

d = pd.read_csv("data/raw/deliveries.csv")
m = pd.read_csv("data/raw/matches.csv")

# 1. One standard name for each ground
venues = {
    "chinnaswamy": "M. Chinnaswamy Stadium, Bengaluru",
    "barsapara": "Barsapara Stadium, Guwahati",
    "mullanpur": "New PCA Stadium, Mullanpur",
    "ekana": "Ekana Cricket Stadium, Lucknow",
}

def fix_venue(name):
    for key, standard in venues.items():
        if key in name.lower():
            return standard
    return name.strip()

d["venue"] = d["venue"].apply(fix_venue)
m["venue"] = m["venue"].apply(fix_venue)

# 2. New columns
d["total_runs"] = d["runs_of_bat"] + d["extras"]
d["over_no"] = d["over"].astype(int) + 1
d["phase"] = "Middle"
d.loc[d["over_no"] <= 6, "phase"] = "Powerplay"
d.loc[d["over_no"] >= 16, "phase"] = "Death"
d.loc[d["innings"] > 2, "phase"] = "Super Over"
d["is_super_over"] = (d["innings"] > 2).astype(int)
d["is_legal"] = ((d["wide"] == 0) & (d["noballs"] == 0)).astype(int)

# 3. Wickets credited to the bowler
not_bowler = ["run out", "runout", "retired hurt", "retired out", "obstructing the field"]
kind = d["wicket_type"].fillna("").str.strip().str.lower()
d["is_bowler_wicket"] = ((kind != "") & ~kind.isin(not_bowler)).astype(int)

d.to_csv("data/clean/deliveries_clean.csv", index=False)
m.to_csv("data/clean/matches_clean.csv", index=False)

print("Venues:", d["venue"].nunique())
print(d["phase"].value_counts())
print("Total runs:", d.loc[d["is_super_over"] == 0, "total_runs"].sum())