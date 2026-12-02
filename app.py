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
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #14213d;
        --muted: #71809b;
        --line: #e4ebf6;
        --blue: #248bfa;
        --purple: #8052eb;
        --canvas: #f5f8ff;
    }

    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(ellipse at 82% 4%, rgba(129, 188, 255, .24), transparent 34rem),
            radial-gradient(ellipse at 12% 18%, rgba(186, 218, 255, .28), transparent 30rem),
            var(--canvas);
        color: var(--ink);
        font-family: "DM Sans", sans-serif;
    }
    [data-testid="stHeader"] { background: rgba(255, 255, 255, .62); }
    [data-testid="stMain"] > div { padding-top: 1.2rem; }
    h1, h2, h3 { color: var(--ink); font-family: "Manrope", sans-serif; letter-spacing: -.035em; }
    h2 { font-size: 1.55rem !important; font-weight: 800 !important; }
    h3 { font-size: 1.15rem !important; font-weight: 800 !important; }
    p, label, [data-testid="stCaptionContainer"] { color: var(--muted); }
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, .88);
        border: 1px solid rgba(220, 230, 245, .95);
        border-radius: 20px;
        padding: 18px 20px;
        box-shadow: 0 12px 32px rgba(69, 100, 150, .08);
        transition: transform .22s ease, box-shadow .22s ease;
    }
    [data-testid="stMetric"]:hover {
        box-shadow: 0 18px 40px rgba(83, 117, 184, .15);
        transform: translateY(-4px);
    }
    [data-testid="stMetricLabel"] { color: #74829a; }
    [data-testid="stMetricValue"] { color: var(--ink); font-family: "Manrope", sans-serif; font-weight: 800; }
    [data-testid="stPlotlyChart"], [data-testid="stDataFrame"] {
        background: #fff;
        border: 1px solid var(--line);
        border-radius: 20px;
        box-shadow: 0 12px 32px rgba(69, 100, 150, .07);
        padding: 8px;
    }
    [data-testid="stPlotlyChart"] { transition: transform .2s ease, box-shadow .2s ease; }
    [data-testid="stPlotlyChart"]:hover { box-shadow: 0 18px 40px rgba(83, 117, 184, .12); transform: translateY(-2px); }
    [data-testid="stTextInput"] input, [data-testid="stSelectbox"] [role="combobox"] {
        background: #fff;
        border: 1px solid #dfe7f3;
        border-radius: 12px;
    }
    [data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"] { background: var(--blue); }
    [data-testid="stDataFrame"] { overflow: hidden; }
    .topbar {
        align-items: center; background: rgba(255,255,255,.78);
        border: 1px solid rgba(222,231,244,.9); border-radius: 18px;
        box-shadow: 0 8px 24px rgba(69,100,150,.06);
        display: flex; justify-content: space-between; margin-bottom: 24px;
        padding: 10px 18px;
    }
    .brand-mark { align-items: center; display: flex; gap: 10px; }
    .brand-icon {
        align-items: center; background: linear-gradient(135deg, #278ff7, #8952eb);
        border-radius: 12px; box-shadow: 0 7px 16px rgba(79,125,235,.25);
        color: white; display: flex; font-size: 22px; height: 42px; justify-content: center; width: 42px;
    }
    .brand-name { color: var(--ink); font: 800 17px "Manrope", sans-serif; }
    .brand-name span { background: linear-gradient(90deg, var(--blue), var(--purple)); background-clip: text; color: transparent; }
    [data-testid="stRadio"] > label { display: none; }
    [data-testid="stRadio"] [role="radiogroup"] { gap: 8px; justify-content: flex-end; }
    [data-testid="stRadio"] [role="radiogroup"] label {
        background: rgba(255,255,255,.72); border: 1px solid #e3eaf5;
        border-radius: 999px; color: #67758d; padding: 8px 15px;
        transition: all .2s ease;
    }
    [data-testid="stRadio"] [role="radiogroup"] label:hover { background: #edf4ff; color: var(--blue); }
    [data-testid="stRadioOption"] > div > div:first-child { display: none !important; }
    [data-testid="stRadioOption"] { padding: 8px 15px !important; }
    [data-testid="stRadioOption"][data-selected="true"] {
        background: linear-gradient(100deg, #dcefff, #eee5ff) !important;
        border-color: #d6e3ff !important; color: #4263c6 !important;
        font-weight: 700;
    }
    [data-testid="stRadioOption"] p { color: inherit !important; margin: 0; }
    [data-testid="stRadio"] input[type="radio"] { accent-color: #6b70df !important; }
    .hero {
        animation: float-in .65s ease both;
        background:
            radial-gradient(circle at 76% 32%, rgba(255,255,255,.72), transparent 12rem),
            linear-gradient(115deg, #eaf5ff 0%, #e9efff 56%, #f5eaff 100%);
        border: 1px solid #dceaff; border-radius: 28px;
        box-shadow: 0 20px 55px rgba(89, 132, 204, .13);
        display: grid; grid-template-columns: 1.15fr .85fr; margin-bottom: 26px;
        min-height: 310px; overflow: hidden; padding: clamp(26px, 4vw, 48px);
        position: relative;
    }
    .hero:before {
        animation: drift 9s ease-in-out infinite;
        background: linear-gradient(135deg, rgba(73,177,255,.18), rgba(157,111,255,.2));
        border-radius: 50%; content: ""; height: 260px; position: absolute;
        right: 18%; top: -150px; width: 260px;
    }
    .hero-copy { align-self: center; position: relative; z-index: 1; }
    .hero-kicker {
        background: rgba(255,255,255,.78); border: 1px solid rgba(255,255,255,.9);
        border-radius: 999px; color: #4a70cc; display: inline-block;
        font-size: 11px; font-weight: 800; letter-spacing: .12em;
        margin-bottom: 14px; padding: 7px 12px; text-transform: uppercase;
    }
    .hero h1 {
        color: var(--ink); font-size: clamp(32px, 4.2vw, 54px); font-weight: 800;
        letter-spacing: -.055em; line-height: 1.06; margin: 0 0 15px; max-width: 650px;
    }
    .hero h1 span {
        background: linear-gradient(90deg, #168fdf, #565fe5 55%, #9851d9);
        background-clip: text; color: transparent;
    }
    .hero p { color: #657591; font-size: 15px; line-height: 1.7; margin: 0; max-width: 520px; }
    .hero-visual { align-items: center; display: flex; justify-content: center; min-height: 220px; position: relative; }
    .music-orb {
        align-items: center; animation: bob 4s ease-in-out infinite;
        background: linear-gradient(145deg, #fff, #dceaff); border: 1px solid white;
        border-radius: 28px; box-shadow: 0 20px 45px rgba(89,112,185,.18);
        color: #586ee4; display: flex; font-size: 68px; height: 158px;
        justify-content: center; left: 3%; position: absolute; top: 14px;
        transform: rotate(-7deg); width: 158px; z-index: 1;
    }
    .assistant-card {
        animation: float-in .9s .15s ease both;
        backdrop-filter: blur(14px); background: rgba(255,255,255,.92);
        border: 1px solid rgba(255,255,255,.95); border-radius: 18px;
        box-shadow: 0 18px 42px rgba(71,99,160,.17);
        max-width: 290px; padding: 17px; position: absolute; right: 2%; top: 92px;
        transform: rotate(-2deg); width: 78%; z-index: 2;
    }
    .assistant-title { color: var(--ink); font: 800 13px "Manrope", sans-serif; }
    .assistant-copy { color: #77849b; font-size: 11px; margin: 4px 0 12px; }
    .sound-wave { align-items: center; display: flex; gap: 4px; height: 36px; }
    .sound-wave i {
        animation: wave 1s ease-in-out infinite alternate;
        background: linear-gradient(180deg, #32b9fa, #8758e9);
        border-radius: 5px; display: block; height: 16px; width: 7px;
    }
    .sound-wave i:nth-child(3n) { animation-delay: .35s; height: 27px; }
    .sound-wave i:nth-child(3n + 1) { animation-delay: .7s; height: 21px; }
    .assistant-chip { background: #f1f5ff; border-radius: 9px; color: #6375bb; display: inline-block; font-size: 10px; margin-top: 8px; padding: 6px 9px; }
    .section-label { color: #7786a0; font-size: 11px; font-weight: 800; letter-spacing: .14em; margin: 28px 0 8px; text-transform: uppercase; }
    @keyframes float-in { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; } }
    @keyframes bob { 0%, 100% { margin-top: 0; } 50% { margin-top: -12px; } }
    @keyframes drift { 0%, 100% { transform: translate(0,0); } 50% { transform: translate(-18px,12px); } }
    @keyframes wave { to { transform: scaleY(.55); } }
    @media (max-width: 800px) {
        .hero { grid-template-columns: 1fr; }
        .hero-visual { min-height: 190px; }
        .music-orb { left: 4%; top: 4px; }
        .assistant-card { right: 4%; top: 54px; width: 72%; }
        .topbar { align-items: flex-start; flex-direction: column; gap: 12px; }
        [data-testid="stRadio"] [role="radiogroup"] { justify-content: flex-start; flex-wrap: wrap; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner="Loading your music library...")
def load_tracks():
    data_path = Path(__file__).resolve().parent / "data" / "tracks.csv"
    return pd.read_csv(data_path)


df = load_tracks()

brand, navigation = st.columns([1, 2.2], vertical_alignment="center")
with brand:
    st.markdown(
        """
        <div class="brand-mark">
            <div class="brand-icon">♪</div>
            <div class="brand-name">Spotify <span>Pulse</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with navigation:
    page = st.radio(
        "Explore",
        ["Home Dashboard", "Music Explorer", "Audio Analysis"],
        horizontal=True,
        label_visibility="collapsed",
    )

if page == "Home Dashboard":
    home_dashboard(df)

elif page == "Music Explorer":
    music_explorer(df)

elif page == "Audio Analysis":
    audio_analysis(df)
