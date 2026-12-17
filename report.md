# Project Report: Netflix Movies and TV Shows Analysis

## 1. Introduction
This project explores the Netflix Movies and TV Shows catalog dataset. It uses Python for data preparation and exploratory analysis, SQLite for storage and SQL querying, and Flask with a browser dashboard for presentation.

## 2. Objectives
- Compare the number of Movies and TV Shows.
- Examine release-year distribution.
- Identify common genres, countries and maturity ratings.
- Compare duration patterns by content type.
- Communicate results through visualizations and SQL queries.

## 3. Dataset
Source: Shivam Bansal, Netflix Movies and TV Shows, Kaggle.
https://www.kaggle.com/datasets/shivamb/netflix-shows

The dataset includes `show_id`, `type`, `title`, `director`, `cast`, `country`, `date_added`, `release_year`, `rating`, `duration`, `listed_in`, and `description`.

## 4. Methodology
1. Download the Kaggle CSV.
2. Inspect rows, columns, data types, missing values and duplicates.
3. Remove duplicate show IDs.
4. Fill missing descriptive values with `Unknown`.
5. Parse date-added values and extract year/month.
6. Extract numeric duration and preserve its content-type meaning.
7. Flag duration outliers with the IQR method.
8. Encode type and rating categories.
9. Generate charts and insights.
10. Load cleaned data into SQLite.
11. Run SQL queries and expose results through Flask APIs.
12. Display results in the web dashboard.

## 5. Implementation
Python libraries: pandas, NumPy, Matplotlib, Seaborn, scikit-learn.
Database: SQLite.
Backend: Flask.
Frontend: HTML, CSS, JavaScript and Chart.js.

## 6. Results
Run `python preprocess.py`, `python analysis.py`, and `python database.py`. Then copy the values from `data/analysis_insights.json` and the generated charts into this section. This report intentionally does not invent dataset results before the original Kaggle file is supplied.

## 7. Limitations
The dataset describes catalog metadata, not actual user views, revenue, ratings from viewers, or watch time. Country values can contain multiple countries; the country chart uses the first listed country as a consistent approximation.

## 8. Conclusion
The project provides an end-to-end data analysis workflow, from raw catalog data to cleaning, visualization, SQL insights and a web dashboard. The final conclusions should be written after running the analysis on the downloaded original Kaggle CSV.
