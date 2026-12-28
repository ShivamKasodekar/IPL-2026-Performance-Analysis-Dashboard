## exploratory data analysis

import pandas as pd

d = pd.read_csv("data/raw/deliveries.csv")
m = pd.read_csv("data/raw/matches.csv")

print(d.shape, m.shape)          # rows and columns
print(d.head())                  # first 5 rows
print(d.isna().sum())            # missing values
print(d["match_no"].nunique())   # number of matches
print(d["innings"].unique())     # above 2 means super over
print(sorted(d["venue"].unique()))
print(sorted(m["venue"].unique()))