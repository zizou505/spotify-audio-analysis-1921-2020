import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

def audio_analysis(df):

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">Sound intelligence</div>
            <h1>Read the DNA of a track.</h1>
            <p>Compare the audio features that shape mood, movement, and musical identity.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    features = [
        "danceability",
        "energy",
        "speechiness",
        "acousticness",
        "instrumentalness",
        "liveness",
        "valence",
        "tempo",
        "popularity"
    ]

    corr = df[features].corr()

    fig, ax = plt.subplots(figsize=(10,8))

    sns.heatmap(
        corr,
        cmap=sns.blend_palette(["#172956", "#6a8cff", "#29e887"], as_cmap=True),
        annot=True,
        ax=ax
    )
    ax.set_facecolor("#121d2f")
    fig.patch.set_facecolor("#121d2f")
    ax.tick_params(colors="#dce6f7")

    st.pyplot(fig)

    feature = st.selectbox(
        "Choose Feature",
        features
    )

    fig2, ax2 = plt.subplots()

    ax2.hist(
        df[feature],
        bins=30
    )

    ax2.set_title(feature)

    st.pyplot(fig2)