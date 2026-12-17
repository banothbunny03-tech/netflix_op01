# Netflix Movies and TV Shows Analysis — FDE Mini Project

## Important dataset note
This project uses the original Kaggle dataset by Shivam Bansal:
https://www.kaggle.com/datasets/shivamb/netflix-shows

The Kaggle CSV is not bundled because this execution environment could not connect to Kaggle. Download it using the steps below. Do not use a generated/synthetic CSV as a substitute for the actual dataset.

## Project objectives
1. Compare Movies and TV Shows available in the dataset.
2. Study release-year patterns.
3. Identify common genres, countries and content ratings.
4. Explore duration patterns for Movies and TV Shows.
5. Present insights in a browser-based dashboard backed by SQLite and Flask.

## Dataset setup
1. Create/login to a Kaggle account.
2. Open the dataset link above and download `netflix_titles.csv`, OR configure Kaggle API credentials.
3. Put the CSV at `data/netflix_titles.csv`.
4. Alternatively, install dependencies and run `python download_dataset.py` after configuring Kaggle API credentials.

## Run the complete project
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python download_dataset.py       # only if Kaggle API is configured and CSV is not already placed
python preprocess.py
python analysis.py
python database.py
python app.py
```
Open http://127.0.0.1:5000

## Project structure
- `download_dataset.py`: downloads original Kaggle data through kagglehub.
- `preprocess.py`: removes duplicate IDs, handles missing values, standardizes fields, parses dates/duration, flags duration outliers and encodes categories.
- `analysis.py`: creates five Matplotlib/Seaborn charts and saves computed insights.
- `database.py`: stores cleaned records in SQLite.
- `sql/queries.sql`: seven analytical SQL queries.
- `app.py`: Flask backend and JSON endpoints.
- `templates/index.html`: dashboard frontend using Chart.js.
- `generate_presentation.py`: builds the project presentation after the dataset has been processed.

## Data cleaning decisions
- Duplicate `show_id` records are removed.
- Missing descriptive text fields are labeled `Unknown` rather than deleting otherwise useful titles.
- `date_added` is parsed as a date; invalid or missing dates remain null.
- `duration_value` extracts the numeric component. Its meaning depends on `type`: minutes for Movies and seasons for TV Shows.
- Duration outliers are flagged with the IQR rule separately for Movies and TV Shows; original duration values are retained.
- `type_encoded` and `rating_encoded` are created for categorical encoding.

## Visualizations
At least four are generated:
1. Movies vs TV Shows
2. Titles by release year
3. Top 12 genres
4. Top 10 countries
5. Most common content ratings

## SQL
Run `sql/queries.sql` against the `netflix_titles` table in `data/netflix.db`. The database is created by `database.py`.

## Limitations
The Kaggle dataset is a snapshot of Netflix catalog information and does not provide actual viewing counts, revenue, user ratings, or popularity. The analysis therefore describes catalog composition, not viewership or commercial success.
