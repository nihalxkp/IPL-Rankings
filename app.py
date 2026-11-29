import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IPL Context-Aware Player Rankings | Demo Tool",
    page_icon="🏏",
    layout="wide"
)

@st.cache_data
def load_data():
    bat = pd.read_csv("ipl_full_batsmen_rankings.csv")
    bowl = pd.read_csv("ipl_full_bowler_rankings.csv")
    allr = pd.read_csv("ipl_full_allrounder_rankings.csv")
    return bat, bowl, allr

bat_df, bowl_df, allr_df = load_data()

# Header
st.title("🏏 Context-Aware IPL Player Ranking Engine — Interactive Demo")
st.caption("Ball-by-Ball Situational Impact, Pressure Multipliers, Recency & Knockout Pedigree | Demo Access for CricTracker")

tab1, tab2, tab3, tab4 = st.tabs([
    "Batters Leaderboard",
    "Bowlers Leaderboard",
    "All-Rounders Leaderboard",
    "Head-to-Head Player Comparison"
])

# =====================================================
# TAB 1: BATTERS
# =====================================================
with tab1:
    st.subheader("Active IPL Batters — Context & Pressure Rankings")
    col1, col2, col3 = st.columns([2, 1.5, 1.5])
    with col1:
        bat_search = st.text_input("Search Batter Name", placeholder="e.g., Klaasen, Kohli, Suryakumar...")
    with col2:
        roles = ["All Roles"] + sorted(bat_df["Role"].dropna().unique().tolist())
        selected_role = st.selectbox("Filter by Tactical Role", roles)
    with col3:
        min_matches_bat = st.slider("Minimum Matches Played", 1, int(bat_df["Matches"].max()), 15)

    filtered_bat = bat_df[bat_df["Matches"] >= min_matches_bat].copy()
    if selected_role != "All Roles":
        filtered_bat = filtered_bat[filtered_bat["Role"] == selected_role]
    if bat_search:
        filtered_bat = filtered_bat[filtered_bat["Player"].str.contains(bat_search, case=False, na=False)]

    st.dataframe(filtered_bat, use_container_width=True, hide_index=True)
    st.download_button(
        "Download Filtered Batters CSV",
        filtered_bat.to_csv(index=False).encode("utf-8"),
        "filtered_ipl_batters.csv",
        "text/csv"
    )

# =====================================================
# TAB 2: BOWLERS
# =====================================================
with tab2:
    st.subheader("Active IPL Bowlers — Wicket Quality & Containment Rankings")
    col1, col2 = st.columns([2, 1.5])
    with col1:
        bowl_search = st.text_input("Search Bowler Name", placeholder="e.g., Bumrah, Narine, Varun...")
    with col2:
        min_wkts = st.slider("Minimum Wickets", 0, int(bowl_df["Total_Wickets"].max()), 10)

    filtered_bowl = bowl_df[bowl_df["Total_Wickets"] >= min_wkts].copy()
    if bowl_search:
        filtered_bowl = filtered_bowl[filtered_bowl["Player"].str.contains(bowl_search, case=False, na=False)]

    st.dataframe(filtered_bowl, use_container_width=True, hide_index=True)
    st.download_button(
        "Download Filtered Bowlers CSV",
        filtered_bowl.to_csv(index=False).encode("utf-8"),
        "filtered_ipl_bowlers.csv",
        "text/csv"
    )

# =====================================================
# TAB 3: ALL-ROUNDERS
# =====================================================
with tab3:
    st.subheader("Pure Two-Way All-Rounders — Low-Variability Balance Rankings")
    ar_search = st.text_input("Search All-Rounder Name", placeholder="e.g., Jadeja, Axar, Hardik, Narine...")
    filtered_allr = allr_df.copy()
    if ar_search:
        filtered_allr = filtered_allr[filtered_allr["Player"].str.contains(ar_search, case=False, na=False)]

    st.dataframe(filtered_allr, use_container_width=True, hide_index=True)
    st.download_button(
        "Download Filtered All-Rounders CSV",
        filtered_allr.to_csv(index=False).encode("utf-8"),
        "filtered_ipl_allrounders.csv",
        "text/csv"
    )

# =====================================================
# TAB 4: SIDE-BY-SIDE COMPARISON
# =====================================================
with tab4:
    st.subheader("Compare Two Players Side-by-Side")
    discipline = st.radio("Select Discipline", ["Batters", "Bowlers"], horizontal=True)
    comp_df = bat_df if discipline == "Batters" else bowl_df
    p1, p2 = st.columns(2)
    with p1:
        player_a = st.selectbox("Player A", comp_df["Player"].tolist(), index=0)
    with p2:
        player_b = st.selectbox("Player B", comp_df["Player"].tolist(), index=min(1, len(comp_df)-1))

    comp_view = comp_df[comp_df["Player"].isin([player_a, player_b])].set_index("Player").T
    st.table(comp_view)
