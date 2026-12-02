import streamlit as st
import pandas as pd
import plotly.express as px


def home_dashboard(df):

    # Create year column
    df["year"] = pd.to_datetime(
        df["release_date"],
        errors="coerce"
    ).dt.year

    st.markdown(
        """
        <section class="hero">
          <div class="hero-copy">
            <div class="hero-kicker">Your music universe</div>
            <h1>Find the signal<br><span>in every song.</span></h1>
            <p>Explore the sound, energy, and popularity patterns hidden across generations of Spotify tracks.</p>
          </div>
          <div class="hero-visual" aria-hidden="true">
            <div class="music-orb">♫</div>
            <div class="assistant-card">
              <div class="assistant-title">✦ AI music assistant</div>
              <div class="assistant-copy">A fresh look at your sound library</div>
              <div class="sound-wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
              <span class="assistant-chip">Your sound, decoded</span>
            </div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    # ======================
    # KPI CARDS
    # ======================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Tracks",
        f"{len(df):,}"
    )

    col2.metric(
        "Artists",
        df["artists"].nunique()
    )

    col3.metric(
        "Average Popularity",
        round(df["popularity"].mean(), 2)
    )

    col4.metric(
        "Top Song",
        df.loc[df["popularity"].idxmax(), "name"]
    )

    st.markdown('<div class="section-label">Popular right now</div>', unsafe_allow_html=True)

    chart_artists, chart_tracks = st.columns(2)
    with chart_artists:
        st.subheader("🏆 Top Artists")

    top_artists = (
        df.groupby("artists")["popularity"]
        .mean()
        .sort_values(ascending=False)
        .head(15)
        .reset_index()
    )

    fig_artists = px.bar(
        top_artists,
        x="popularity",
        y="artists",
        orientation="h",
        color="popularity",
        color_continuous_scale=["#6abcf5", "#5377e7", "#9d63e8"],
    )
    fig_artists.update_layout(template="plotly_white", height=450, coloraxis_showscale=False)
    fig_artists.update_xaxes(showgrid=True, gridcolor="#eaf0f8")
    fig_artists.update_yaxes(showgrid=False)

    with chart_artists:
        st.plotly_chart(fig_artists, use_container_width=True)

    with chart_tracks:
        st.subheader("🎶 Top Tracks")

    top_songs = (
        df.sort_values(
            "popularity",
            ascending=False
        )
        .head(15)
    )

    fig_songs = px.bar(
        top_songs,
        x="popularity",
        y="name",
        orientation="h",
        color="popularity",
        color_continuous_scale=["#64c8ee", "#6381ed", "#b060e4"],
    )
    fig_songs.update_layout(template="plotly_white", height=450, coloraxis_showscale=False)
    fig_songs.update_xaxes(showgrid=True, gridcolor="#eaf0f8")
    fig_songs.update_yaxes(showgrid=False)

    with chart_tracks:
        st.plotly_chart(fig_songs, use_container_width=True)

    # ======================
    # POPULARITY TREND
    # ======================

    st.subheader("📈 Popularity Trend")

    trend = (
        df.groupby("year")["popularity"]
        .mean()
        .reset_index()
    )

    fig_trend = px.line(
        trend,
        x="year",
        y="popularity",
        markers=True,
        template="plotly_white",
    )
    fig_trend.update_traces(line_color="#5179e8", marker_color="#9a5ce5", line_width=3)
    fig_trend.update_layout(height=390)
    fig_trend.update_yaxes(showgrid=True, gridcolor="#eaf0f8")

    st.plotly_chart(
        fig_trend,
        use_container_width=True
    )

    # ======================
    # HISTOGRAMS
    # ======================

    col1, col2 = st.columns(2)

    with col1:

        fig_pop = px.histogram(
            df,
            x="popularity",
            nbins=50,
            template="plotly_white",
            color_discrete_sequence=["#6c8ded"],
        )

        st.plotly_chart(
            fig_pop,
            use_container_width=True
        )

    with col2:

        fig_energy = px.histogram(
            df,
            x="energy",
            nbins=50,
            template="plotly_white",
            color_discrete_sequence=["#aa69df"],
        )

        st.plotly_chart(
            fig_energy,
            use_container_width=True
        )

    # ======================
    # TOP 300 TABLE
    # ======================

    st.subheader("🏅 Top 300 Songs")

    top300 = (
        df.sort_values(
            "popularity",
            ascending=False
        )[
            [
                "name",
                "artists",
                "popularity",
                "release_date"
            ]
        ]
        .head(300)
    )

    st.dataframe(
        top300,
        height=600,
        use_container_width=True
    )