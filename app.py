from pathlib import Path

import streamlit as st
import pandas as pd

from level2_dashboard.home_dashboard import home_dashboard
from level2_dashboard.music_explorer import music_explorer
from level2_dashboard.audio_analysis import audio_analysis

st.set_page_config(
    page_title="Spotify Pulse",
    page_icon="🎵",
    layout="wide"
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

    :root {
        --ink: #f5f7fb;
        --muted: #8d9ab3;
        --panel: rgba(20, 29, 48, .82);
        --line: rgba(147, 168, 205, .16);
        --green: #29e887;
        --blue: #6a8cff;
    }

    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(circle at 80% 0%, rgba(52, 104, 255, .18), transparent 30rem),
            radial-gradient(circle at 15% 15%, rgba(41, 232, 135, .12), transparent 25rem),
            #080d18;
        color: var(--ink);
        font-family: "DM Sans", sans-serif;
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #101a2d 0%, #0b1220 100%);
        border-right: 1px solid var(--line);
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3,
    h1, h2, h3 { font-family: "Space Grotesk", sans-serif; }
    [data-testid="stSidebar"] .stRadio label { color: var(--muted); }
    [data-testid="stSidebar"] .stRadio label:hover { color: var(--green); }
    [data-testid="stMetric"] {
        background: var(--panel);
        border: 1px solid var(--line);
        border-radius: 18px;
        padding: 18px 20px;
        box-shadow: 0 16px 40px rgba(0, 0, 0, .18);
        transition: transform .25s ease, border-color .25s ease;
    }
    [data-testid="stMetric"]:hover {
        border-color: rgba(41, 232, 135, .55);
        transform: translateY(-4px);
    }
    [data-testid="stMetricLabel"] { color: var(--muted); }
    [data-testid="stMetricValue"] { color: var(--ink); font-family: "Space Grotesk", sans-serif; }
    [data-testid="stPlotlyChart"], [data-testid="stDataFrame"] {
        background: var(--panel);
        border: 1px solid var(--line);
        border-radius: 18px;
        padding: 8px;
    }
    .brand-mark {
        align-items: center; display: flex; gap: 10px; margin: 8px 0 34px;
    }
    .brand-icon {
        align-items: center; background: var(--green); border-radius: 12px;
        color: #07140e; display: flex; font-size: 22px; height: 40px;
        justify-content: center; width: 40px;
    }
    .brand-name { color: var(--ink); font: 700 18px "Space Grotesk", sans-serif; }
    .brand-name span { color: var(--green); }
    .hero {
        animation: rise .65s ease both;
        background: linear-gradient(120deg, rgba(33, 54, 87, .82), rgba(16, 29, 50, .48));
        border: 1px solid var(--line); border-radius: 24px; margin-bottom: 26px;
        overflow: hidden; padding: 30px; position: relative;
    }
    .hero:after {
        animation: pulse 5s ease-in-out infinite;
        background: var(--green); border-radius: 50%; content: "";
        filter: blur(2px); height: 180px; opacity: .13; position: absolute;
        right: 8%; top: -90px; width: 180px;
    }
    .hero-kicker { color: var(--green); font-size: 12px; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; }
    .hero h1 { font-size: clamp(30px, 4vw, 52px); margin: 8px 0; }
    .hero p { color: var(--muted); margin: 0; max-width: 620px; }
    .section-label { color: var(--muted); font-size: 12px; font-weight: 700; letter-spacing: .14em; margin: 30px 0 8px; text-transform: uppercase; }
    @keyframes rise { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
    @keyframes pulse { 0%, 100% { transform: scale(1); opacity: .1; } 50% { transform: scale(1.25); opacity: .2; } }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner="Loading your music library...")
def load_tracks():
    data_path = Path(__file__).resolve().parent / "data" / "tracks.csv"
    return pd.read_csv(data_path)


df = load_tracks()

st.sidebar.markdown(
    """
    <div class="brand-mark">
        <div class="brand-icon">♪</div>
        <div class="brand-name">Spotify <span>Pulse</span></div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.sidebar.caption("AI-inspired music intelligence")

page = st.sidebar.radio(
    "Explore",
    [
        "Home Dashboard",
        "Music Explorer",
        "Audio Analysis"
    ]
)

if page == "Home Dashboard":
    home_dashboard(df)

elif page == "Music Explorer":
    music_explorer(df)

elif page == "Audio Analysis":
    audio_analysis(df)
