# IPL 2026 Performance Analysis Dashboard

Data cleaning, validation, and SQL analysis of IPL 2026 ball-by-ball and match data.

> **Status:** The Power BI dashboard is in progress.

## Tools

- Python
- Pandas
- SQLite

## Folder Structure

```text
ipl-project/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── raw/
│   │   ├── README.md
│   │   ├── batting_stats.csv
│   │   ├── bowling_stats.csv
│   │   ├── deliveries.csv
│   │   ├── fielding_stats.csv
│   │   ├── matches.csv
│   │   ├── points_table.csv
│   │   ├── squads.csv
│   │   └── venues.csv
│   └── clean/
│       ├── deliveries_clean.csv
│       ├── matches_clean.csv
│       └── total_mismatches.csv
├── scripts/
│   ├── check.py
│   ├── clean.py
│   ├── explore.py
│   └── run_sql.py
└── sql/
    └── analysis.sql
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the scripts in order from the project root:

```bash
python scripts/clean.py
python scripts/check.py
python scripts/run_sql.py
```

1. `scripts/clean.py` standardizes venue names, adds derived columns (`total_runs`, `over_no`, `phase`, `is_super_over`, `is_legal`, `is_bowler_wicket`), and writes `data/clean/deliveries_clean.csv` and `data/clean/matches_clean.csv`.
2. `scripts/check.py` compares ball-by-ball innings totals against `matches_clean.csv` and saves any discrepancies to `data/clean/total_mismatches.csv`.
3. `scripts/run_sql.py` loads `data/clean/deliveries_clean.csv` into `data/ipl.db` (SQLite) and runs the queries in `sql/analysis.sql`.

## Findings

All figures below are taken directly from the script outputs (excluding Super Overs where noted in the queries):

### Overview (`clean.py`, `check.py`, `analysis.sql`)

- **Matches:** 74
- **Venues (standardized):** 13
- **Total Runs (non-Super Over):** 27,391
- **Sixes:** 1,426
- **Fours:** 2,332
- **Deliveries by Phase:** Middle (8,086), Powerplay (5,519), Death (3,868), Super Over (4)
- **Data Validation (`check.py`):** 38 matches compared; 19 had differences between ball-by-ball totals and match-level innings scores (recorded in `data/clean/total_mismatches.csv`).

### Run Rate by Phase

| Phase | Run Rate |
| --- | ---: |
| Death | 10.76 |
| Powerplay | 10.08 |
| Middle | 9.29 |

### Top 10 Batters (Runs)

| Batter | Runs |
| --- | ---: |
| Vaibhav Sooryavanshi | 776 |
| Shubman Gill | 732 |
| Sai Sudharsan | 722 |
| Virat Kohli | 675 |
| Heinrich Klaasen | 624 |
| Ishan Kishan | 604 |
| Rahul | 593 |
| Mitchell Marsh | 563 |
| Abhishek Sharma | 563 |
| Jos Buttler | 526 |

### Top 10 Bowlers (Bowler Wickets)

| Bowler | Wickets |
| --- | ---: |
| Kagiso Rabada | 29 |
| Bhuvneshwar Kumar | 28 |
| Jofra Archer | 25 |
| Rashid Khan | 21 |
| Anshul Kamboj | 21 |
| Eshan Malinga | 20 |
| Rasikh Salam Dar | 19 |
| Mohammed Siraj | 19 |
| Kartik Tyagi | 18 |
| Jason Holder | 17 |

### Average 1st-Innings Score by Venue

| Venue | Avg 1st-Innings Score |
| --- | ---: |
| Sawai Mansingh Stadium, Jaipur | 224.5 |
| Himachal Pradesh Cricket Association Stadium, Dharamsala | 220.8 |
| Wankhede Stadium, Mumbai | 219.6 |
| New PCA Stadium, Mullanpur | 218.3 |
| Rajiv Gandhi International Stadium, Hyderabad | 208.4 |
| M. Chinnaswamy Stadium, Bengaluru | 195.8 |
| MA Chidambaram Stadium, Chennai | 186.6 |
| Narendra Modi Stadium, Ahmedabad | 181.9 |
| Shaheed Veer Narayan Singh International Stadium, Raipur | 179.0 |
| Ekana Cricket Stadium, Lucknow | 172.6 |
| Arun Jaitley Stadium, Delhi | 171.4 |
| Eden Gardens, Kolkata | 168.4 |
| Barsapara Stadium, Guwahati | 159.7 |

## Data Source

Public IPL 2026 dataset for educational use. The dataset notes credit ESPNcricinfo, the official IPL website and Google.
