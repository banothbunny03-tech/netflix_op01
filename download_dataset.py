"""
Download the original Netflix Movies and TV Shows dataset from Kaggle.
First-time setup:
  1. Create a Kaggle account.
  2. Generate an API token from Kaggle -> Settings -> API -> Create New Token.
  3. Save kaggle.json in ~/.kaggle/ (Linux/Mac) or C:\\Users\\<you>\\.kaggle\\ (Windows).
  4. Run: python download_dataset.py
"""
from pathlib import Path
import shutil
import kagglehub

DEST = Path("data/netflix_titles.csv")
DEST.parent.mkdir(parents=True, exist_ok=True)

dataset_path = kagglehub.dataset_download("shivamb/netflix-shows")
source = Path(dataset_path) / "netflix_titles.csv"
if not source.exists():
    candidates = list(Path(dataset_path).glob("*.csv"))
    if not candidates:
        raise FileNotFoundError(f"No CSV found in Kaggle download: {dataset_path}")
    source = candidates[0]
shutil.copy2(source, DEST)
print(f"Dataset saved to {DEST.resolve()}")
print("Source: https://www.kaggle.com/datasets/shivamb/netflix-shows")
