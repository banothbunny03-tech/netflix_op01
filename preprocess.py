from pathlib import Path
import pandas as pd
import numpy as np

RAW = Path("data/netflix_titles.csv")
OUT = Path("data/cleaned_netflix.csv")
ENCODED = Path("data/encoded_netflix.csv")
Path("data").mkdir(exist_ok=True)

def clean_data():
    if not RAW.exists():
        raise FileNotFoundError("Dataset missing. Run `python download_dataset.py` first.")
    df = pd.read_csv(RAW)
    initial_rows = len(df)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    df = df.drop_duplicates(subset=["show_id"]).copy()

    # Standardize text columns and retain missing values as explicit Unknown labels.
    text_cols = ["type", "title", "director", "cast", "country", "rating", "duration", "listed_in", "description"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()
    df["type"] = df["type"].str.title()
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
    df["date_added_year"] = df["date_added"].dt.year
    df["date_added_month"] = df["date_added"].dt.month
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
    df["release_year"] = df["release_year"].fillna(df["release_year"].median()).astype(int)

    # Parse the first numeric component from duration. For Movies it is minutes;
    # for TV Shows it is number of seasons, so keep the type label alongside it.
    df["duration_value"] = pd.to_numeric(df["duration"].str.extract(r"(\d+)")[0], errors="coerce")
    df["duration_value"] = df["duration_value"].fillna(df.groupby("type")["duration_value"].transform("median"))
    df["duration_value"] = df["duration_value"].fillna(0)

    # Outlier flag using IQR, calculated separately for Movies and TV Shows.
    df["duration_outlier"] = False
    for kind, idx in df.groupby("type").groups.items():
        vals = df.loc[idx, "duration_value"]
        q1, q3 = vals.quantile(.25), vals.quantile(.75)
        iqr = q3 - q1
        if iqr > 0:
            df.loc[idx, "duration_outlier"] = (vals < q1 - 1.5*iqr) | (vals > q3 + 1.5*iqr)

    # Encoding for simple categorical analysis/model-ready data.
    df["type_encoded"] = df["type"].map({"Movie": 0, "TV Show": 1}).fillna(-1).astype(int)
    df["rating_encoded"] = df["rating"].astype("category").cat.codes

    df.to_csv(OUT, index=False, date_format="%Y-%m-%d")
    df.to_csv(ENCODED, index=False, date_format="%Y-%m-%d")
    report = {
        "initial_rows": int(initial_rows),
        "cleaned_rows": int(len(df)),
        "duplicates_removed": int(initial_rows-len(df)),
        "missing_values_after_cleaning": {k:int(v) for k,v in df.isna().sum().items()},
        "duration_outliers_flagged": int(df["duration_outlier"].sum()),
        "columns": list(df.columns)
    }
    Path("data/cleaning_summary.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    return df

if __name__ == "__main__":
    clean_data()
