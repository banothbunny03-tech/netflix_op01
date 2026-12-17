from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import json

DATA = Path("data/cleaned_netflix.csv")
CHARTS = Path("charts")
CHARTS.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid")

def run_analysis():
    if not DATA.exists():
        raise FileNotFoundError("Run `python preprocess.py` first.")
    df = pd.read_csv(DATA)
    insights = {}
    insights["total_titles"] = int(len(df))
    insights["movies"] = int((df.type == "Movie").sum())
    insights["tv_shows"] = int((df.type == "TV Show").sum())
    insights["top_release_year"] = int(df.release_year.value_counts().idxmax())
    insights["top_rating"] = str(df.rating.value_counts().idxmax())

    # 1. Movies vs TV shows
    plt.figure(figsize=(7,5))
    sns.countplot(data=df, x="type", order=df.type.value_counts().index)
    plt.title("Netflix Content: Movies vs TV Shows")
    plt.xlabel("Content type"); plt.ylabel("Number of titles")
    plt.tight_layout(); plt.savefig(CHARTS/"01_content_type.png", dpi=160); plt.close()

    # 2. Release year trend
    yearly = df.groupby("release_year").size().reset_index(name="titles")
    yearly = yearly[yearly.release_year >= 2000]
    plt.figure(figsize=(10,5))
    sns.lineplot(data=yearly, x="release_year", y="titles", marker="o")
    plt.title("Netflix Titles by Release Year (2000 onwards)")
    plt.xlabel("Release year"); plt.ylabel("Number of titles")
    plt.tight_layout(); plt.savefig(CHARTS/"02_release_year_trend.png", dpi=160); plt.close()

    # 3. Top genres (explode comma-separated genres)
    genres = df[df.listed_in.notna()].assign(genre=df.listed_in.str.split(", ")).explode("genre")
    top_genres = genres[genres.genre != "Unknown"].genre.value_counts().head(12).sort_values()
    plt.figure(figsize=(9,6))
    top_genres.plot(kind="barh")
    plt.title("Top 12 Netflix Genres")
    plt.xlabel("Number of titles"); plt.ylabel("Genre")
    plt.tight_layout(); plt.savefig(CHARTS/"03_top_genres.png", dpi=160); plt.close()
    insights["top_genres"] = {str(k):int(v) for k,v in top_genres.sort_values(ascending=False).items()}

    # 4. Top countries (first listed country for a consistent single-country comparison)
    countries = df[df.country != "Unknown"].country.str.split(", ").str[0].value_counts().head(10).sort_values()
    plt.figure(figsize=(9,6))
    countries.plot(kind="barh")
    plt.title("Top 10 Countries by Netflix Titles")
    plt.xlabel("Number of titles"); plt.ylabel("Country")
    plt.tight_layout(); plt.savefig(CHARTS/"04_top_countries.png", dpi=160); plt.close()
    insights["top_countries"] = {str(k):int(v) for k,v in countries.sort_values(ascending=False).items()}

    # 5. Content ratings
    ratings = df.rating.value_counts().head(10).sort_values()
    plt.figure(figsize=(8,5))
    ratings.plot(kind="barh")
    plt.title("Most Common Content Ratings")
    plt.xlabel("Number of titles"); plt.ylabel("Rating")
    plt.tight_layout(); plt.savefig(CHARTS/"05_content_ratings.png", dpi=160); plt.close()

    Path("data/analysis_insights.json").write_text(json.dumps(insights, indent=2))
    print(json.dumps(insights, indent=2))
    return insights

if __name__ == "__main__":
    run_analysis()
