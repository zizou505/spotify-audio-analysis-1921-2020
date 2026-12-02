# Spotify Audio Analysis (1921-2020)

A Python and Streamlit project for exploring Spotify track data. The dashboard reads `data/tracks.csv` and presents track popularity, release-year trends, and audio-feature analysis.

## Dashboard

The Streamlit app has three pages and a bright blue-violet visual theme with animated music-inspired accents, gradient headings, and white chart and metric cards.

### Home Dashboard

- Summary metrics for track count, distinct artist credits, average popularity, and the most popular track.
- Top 15 artist credits by average popularity and top 15 tracks by popularity.
- Average popularity by release year.
- Popularity and energy distributions.
- A table of the top 300 tracks.

### Music Explorer

- Search track names without case sensitivity.
- Filter by popularity from 0 to 100.
- Browse matching track names, artist credits, popularity, and release dates.

### Audio Analysis

- Correlation heatmap for danceability, energy, speechiness, acousticness, instrumentalness, liveness, valence, tempo, and popularity.
- Select a feature to view its distribution.

The animated assistant card is a visual design element; the dashboard does not connect to an AI service or Spotify API.

## Run locally

From the repository root, create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the app on Windows using the working project and virtual-environment paths:

```powershell
cd C:\Users\AZIZ\Desktop\spotify\spotify-audio-analysis-1921-2020
& C:\Users\AZIZ\spotify-audio-analysis-1921-2020\.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS or Linux, activate the environment and run Streamlit:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`. Run the command from the repository root so the app can find `data/tracks.csv`. The app resolves the CSV relative to `app.py`.

## Project structure

```text
.
├── app.py
├── data/
│   ├── artists.csv
│   ├── dict_artists.json
│   └── tracks.csv
├── level1_data_preparation/
│   ├── data_cleaning.py
│   └── feature_engineering.py
├── level2_dashboard/
│   ├── audio_analysis.py
│   ├── home_dashboard.py
│   └── music_explorer.py
├── level3_ai/
│   ├── ai_insights.py
│   ├── popularity_prediction.py
│   └── recommendation_system.py
├── requirements.txt
└── test_dataset.py
```

## Dataset inspection

From the repository root, print the track CSV columns and first five rows:

```bash
python test_dataset.py
```

## Level 3 examples

The standalone scripts in `level3_ai/` are not connected to the Streamlit dashboard. They expect `data/processed/final_dataset.csv`, which is not included in the repository. The file should contain the columns needed by each script: `decade`, `popularity`, `danceability`, `energy`, `tempo`, `valence`, and `acousticness`.
