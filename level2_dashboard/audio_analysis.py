import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

def audio_analysis(df):

    st.markdown(
        """
        <div class="hero">
          <div class="hero-copy">
            <div class="hero-kicker">Sound intelligence</div>
            <h1>Read the DNA<br><span>of a track.</span></h1>
            <p>Compare the audio features that shape mood, movement, and musical identity.</p>
          </div>
          <div class="hero-visual" aria-hidden="true">
            <div class="music-orb">♫</div>
            <div class="assistant-card">
              <div class="assistant-title">✦ Audio intelligence</div>
              <div class="assistant-copy">Every track has a story in its sound</div>
              <div class="sound-wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
              <span class="assistant-chip">Explore the frequencies</span>
            </div>
          </div>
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

    fig, ax = plt.subplots(figsize=(10, 8))

    sns.heatmap(
        corr,
        cmap=sns.blend_palette(["#e7efff", "#8ba6f3", "#7253d6"], as_cmap=True),
        annot=True,
        ax=ax
    )
    ax.set_facecolor("#ffffff")
    fig.patch.set_facecolor("#ffffff")
    ax.tick_params(colors="#33415c")

    st.pyplot(fig)

    feature = st.selectbox(
        "Choose Feature",
        features
    )

    fig2, ax2 = plt.subplots()

    ax2.hist(
        df[feature],
        bins=30,
        color="#7387e8",
        edgecolor="#ffffff",
    )

    ax2.set_title(feature)
    ax2.set_facecolor("#ffffff")
    fig2.patch.set_facecolor("#ffffff")
    ax2.tick_params(colors="#52617b")

    st.pyplot(fig2)