import sqlite3
import pandas as pd

con = sqlite3.connect("data/ipl.db")
pd.read_csv("data/clean/deliveries_clean.csv").to_sql(
    "deliveries", con, if_exists="replace", index=False)

with open("sql/analysis.sql") as f:
    blocks = f.read().split("-- name: ")[1:]

for block in blocks:
    name, query = block.split("\n", 1)
    print("\n##", name)
    print(pd.read_sql(query, con).to_string(index=False))

con.close()