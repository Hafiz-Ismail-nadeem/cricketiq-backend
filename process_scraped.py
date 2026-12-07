"""
process_scraped.py  -  Clean the SCRAPED data and build training files
=======================================================================
Input : scraping/scraped_raw.csv            (created by scraping/scrape_data.py)
Output: processed_scraped_full.csv          (one row per player, career totals)
        processed_scraped_yearly.csv        (career snapshots, year 1..10)

This is the scraped-data twin of process_data.py (which stays untouched and
keeps working on the original CSV dataset).

Important difference: Wikipedia's tables do NOT contain innings, balls faced
or strike rate, so the scraped pipeline simply does not use them (the original
pipeline had to invent a strike rate; here we choose not to fabricate data).

Run from the project root:
    python process_scraped.py
"""

import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT_CSV = os.path.join(HERE, "scraping", "scraped_raw.csv")
OUT_FULL = os.path.join(HERE, "processed_scraped_full.csv")
OUT_YEARLY = os.path.join(HERE, "processed_scraped_yearly.csv")

FORMAT_TO_KEEP = "Test"      # scraped rows have a Format column; keep one format
MIN_MATCHES = 10             # ~ the "15 innings" filter of the original pipeline
MIN_RUNS = 300               # same filter as the original pipeline


def main():
    if not os.path.exists(INPUT_CSV):
        raise SystemExit(f"{INPUT_CSV} not found. Run scraping/scrape_data.py first.")

    print(f"Loading {INPUT_CSV} ...")
    df = pd.read_csv(INPUT_CSV)
    df.columns = [c.strip() for c in df.columns]
    print("Raw shape:", df.shape)
    print(df.dtypes, "\n")

    # --- 1. datatypes -----------------------------------------------------
    numeric_cols = ["Matches", "Runs", "Batting Average", "Hundreds", "Fifties",
                    "First_Year", "Last_Year"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # --- 2. missing values -------------------------------------------------
    # Batting average is empty for players who were never dismissed, and the
    # years are empty if the page did not list them. We cannot train on those.
    before = len(df)
    df = df.dropna(subset=["Matches", "Runs", "Batting Average", "First_Year", "Last_Year"])
    print(f"Dropped {before - len(df)} rows with missing key values.")
    # hundreds/fifties missing -> 0 (the table shows 0/0 or nothing)
    df[["Hundreds", "Fifties"]] = df[["Hundreds", "Fifties"]].fillna(0)

    # --- 3. keep one format ------------------------------------------------
    if "Format" in df.columns:
        df = df[df["Format"] == FORMAT_TO_KEEP]

    # --- 4. unique player names -------------------------------------------
    # Same name can appear in two countries, so we add the country like the
    # original dataset did, e.g. "Sachin Tendulkar (India)".
    df["Player Name"] = df["Player Name"].astype(str).str.strip() + " (" + df["Country"].astype(str) + ")"
    before = len(df)
    df = df.drop_duplicates(subset=["Player Name"])
    print(f"Removed {before - len(df)} duplicate players.")

    # --- 5. career length --------------------------------------------------
    df["Total_Career_Years"] = (df["Last_Year"] - df["First_Year"] + 1).clip(lower=1).astype(int)

    # --- 6. filter low-activity players -----------------------------------
    before = len(df)
    df = df[(df["Matches"] >= MIN_MATCHES) & (df["Runs"] >= MIN_RUNS)]
    print(f"Filtered {before - len(df)} players with < {MIN_MATCHES} matches or < {MIN_RUNS} runs. "
          f"Remaining: {len(df)}")

    # --- 7. remove impossible values (outliers caused by scraping errors) --
    df = df[(df["Batting Average"] > 0) & (df["Batting Average"] < 120)]
    df = df.reset_index(drop=True)

    # --- 8. yearly snapshots (same idea as process_data.py) ----------------
    # We only have career TOTALS, so a "year N" snapshot is the career spread
    # evenly over the career: totals * (N / total_years).
    snapshots = []
    for _, row in df.iterrows():
        total_years = int(row["Total_Career_Years"])
        for yr in range(1, min(10, total_years) + 1):
            ratio = yr / total_years
            snapshots.append({
                "Player Name": row["Player Name"],
                "Year_Category": yr,
                "Matches": int(row["Matches"] * ratio),
                "Runs": int(row["Runs"] * ratio),
                "Batting Average": round(row["Batting Average"], 2),
                "Hundreds": int(row["Hundreds"] * ratio),
                "Fifties": int(row["Fifties"] * ratio),
                "Total_Career_Years": total_years,
            })
    yearly = pd.DataFrame(snapshots)

    keep = ["Player Name", "Country", "Years Active", "Matches", "Runs", "High Score",
            "Batting Average", "Hundreds", "Fifties", "Total_Career_Years"]
    df[keep].to_csv(OUT_FULL, index=False)
    yearly.to_csv(OUT_YEARLY, index=False)

    print(f"\nSaved {OUT_FULL}  ({len(df)} players)")
    print(f"Saved {OUT_YEARLY}  ({len(yearly)} rows)")
    print("\nSummary statistics:")
    print(df[["Matches", "Runs", "Batting Average", "Hundreds", "Fifties",
              "Total_Career_Years"]].describe().round(2))


if __name__ == "__main__":
    main()
