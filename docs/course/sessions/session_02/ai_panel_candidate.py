"""AI-suggested helper to compute annual percentage growth in a country panel.

Contains two intentional panel bugs for Session 2's Economist-in-the-Loop audit.
Commit the original file in Git before repairing the two lines marked BUG.
"""

import pandas as pd


def add_annual_growth(panel, level_col, out_col):
    """Return a sorted copy of panel with annual percentage growth stored in out_col."""
    # Step 1: Sort rows by country ("CHN" then "ITA") and calendar year (2000..2023)
    df = panel.sort_values(["country_code", "year"]).reset_index(drop=True).copy()

    # Step 2: Group by country and check whether adjacent rows are consecutive calendar years
    by_country = df.groupby("country_code")
    prev_year = df["year"].shift(1)
    consecutive = (df["year"] - prev_year) == 1

    # Step 3: Pull last year's level and compute percentage growth 100 * (Y_t / Y_{t-1} - 1)
    prev_level = df[level_col].shift(1)  # BUG 1: ungrouped shift crosses country boundaries!
    raw_growth = 100.0 * (df[level_col] / prev_level - 1.0)
    df[out_col] = raw_growth             # BUG 2: missing consecutive-year mask!
    return df
