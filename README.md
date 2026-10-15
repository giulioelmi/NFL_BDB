# NFL Big Data Bowl 2026

Our UCLA MSBA '26 team's work on the [NFL Big Data Bowl 2026](https://www.kaggle.com/competitions/nfl-big-data-bowl-2026-prediction)
prediction competition: given player tracking data up to the moment the ball is thrown,
predict where each player will be while the ball is in the air.

## What's inside

| Path | What it does |
|---|---|
| `notebooks/NFLBDB_analysis1.ipynb` | Exploratory analysis: merges the weekly input and output files, checks data size, plays and players, looks for outliers in play length, and animates a single play on the field. |
| `src/one_file.py` | `merge_csv_folder(path)`: stacks every CSV in a folder into one DataFrame. |

## Run it

1. Download the competition data from Kaggle.
2. Set `data_path` in the notebook to the `train/` folder.
3. `pip install pandas seaborn matplotlib`, then run the notebook top to bottom.

The data itself isn't in the repo (it's large and covered by Kaggle's terms).
