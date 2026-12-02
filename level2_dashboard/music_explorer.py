import streamlit as st

def music_explorer(df):

    st.markdown(
        """
        <div class="hero">
          <div class="hero-copy">
            <div class="hero-kicker">Discover</div>
            <h1>Explore your<br><span>next favorite.</span></h1>
            <p>Search through the catalog and tune the popularity range to find a track that fits the moment.</p>
          </div>
          <div class="hero-visual" aria-hidden="true">
            <div class="music-orb">♫</div>
            <div class="assistant-card">
              <div class="assistant-title">✦ Discovery mode</div>
              <div class="assistant-copy">Millions of songs. One perfect match.</div>
              <div class="sound-wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
              <span class="assistant-chip">Find your next repeat</span>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    search = st.text_input("Search a song")

    popularity = st.slider(
        "Popularity",
        0,
        100,
        (0,100)
    )

    filtered = df[
        (df["popularity"] >= popularity[0]) &
        (df["popularity"] <= popularity[1])
    ]

    if search:
        filtered = filtered[
            filtered["name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.caption(f"{len(filtered):,} tracks match your current filters")

    st.dataframe(
        filtered[
            [
                "name",
                "artists",
                "popularity",
                "release_date"
            ]
        ],
        height=620,
        use_container_width=True,
    )