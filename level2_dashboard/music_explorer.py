import streamlit as st

def music_explorer(df):

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">Discover</div>
            <h1>Explore your next favorite.</h1>
            <p>Search through the catalog and tune the popularity range to find a track that fits the moment.</p>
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