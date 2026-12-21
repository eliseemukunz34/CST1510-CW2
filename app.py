
import pandas as pd
import streamlit as st
from data_loader import load_data
from auth import register_user, login_user
from player import Player

# Page setup
st.set_page_config(
    page_title="Basketball Dashboard",
    layout="wide"
)

# Check login status
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Login and registration page
if not st.session_state.logged_in:

    st.title("Basketball Statistics Dashboard")

    choice = st.sidebar.selectbox(
        "Menu", ["Login", "Register"]
    )

    # Login
    if choice == "Login":

        st.header("Login")

        username = st.text_input(
            "Username", key="login_username"
        )

        password = st.text_input(
            "Password", type="password", key="login_password"
        )

        if st.button("Login"):

            if len(password.encode("utf-8")) > 72:
                st.error("Incorrect username or password.")

            elif login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()

            else:
                st.error("Incorrect username or password.")

    # Registration
    else:

        st.header("Create an Account")

        username = st.text_input(
            "Username", key="register_username"
        )

        password = st.text_input(
            "Password", type="password", key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm Password", type="password"
        )

        if st.button("Register"):

            if username.strip() == "" or password == "":
                st.error("Please complete all fields.")

            elif len(password) < 8:
                st.error("Password must contain at least 8 characters.")

            elif len(password.encode("utf-8")) > 72:
                st.error("Password is too long.")

            elif password != confirm_password:
                st.error("Passwords do not match.")

            elif register_user(username, password):
                st.success("Account created successfully. Please log in.")

            else:
                st.error("Username already exists.")

    st.stop()

# Logout
st.sidebar.write("Welcome,", st.session_state.username)

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()

# Dashboard title
st.title("Basketball Statistics Dashboard")
st.subheader("NBA 2024-2025 Season")

# Load player data
players = load_data()
data = players.copy()

# Search and filters
st.sidebar.header("Filter Players")

search = st.sidebar.text_input("Search Player")

teams = ["All"] + sorted(data["Team"].unique().tolist())
team = st.sidebar.selectbox("Select Team", teams)

positions = ["All"] + sorted(data["Pos"].unique().tolist())
position = st.sidebar.selectbox("Select Position", positions)

# Search by player name
if search != "":
    data = data[
        data["Player"].str.contains(
            search, case=False, regex=False
        )
    ]

# Filter by team
if team != "All":
    data = data[data["Team"] == team]

# Filter by position
if position != "All":
    data = data[data["Pos"] == position]

# Display player statistics
st.metric("Total Player Records", len(data))

st.header("Player Statistics")

if data.empty:
    st.warning("No players found.")

else:
    st.dataframe(data)

    # Display top 10 scorers
    st.header("Top 10 Scorers")

    top_players = data.sort_values("PTS", ascending=False)
    top_players = top_players.head(10)

    st.bar_chart(top_players.set_index("Player")["PTS"])

# Player comparison
st.header("Compare Players")

player_names = sorted(players["Player"].unique().tolist())

if len(player_names) < 2:
    st.warning("At least two players are needed for comparison.")

else:

    player1 = st.selectbox(
        "Select First Player", player_names
    )

    player2 = st.selectbox(
        "Select Second Player", player_names, index=1
    )

    # Check if the same player is selected
    if player1 == player2:
        st.warning("Please select two different players.")

    else:

        first = players[players["Player"] == player1].iloc[0]
        second = players[players["Player"] == player2].iloc[0]

        # Create first player object
        first_player = Player(
            first["Player"],
            first["Team"],
            first["PTS"],
            first["TRB"],
            first["AST"]
        )

        # Create second player object
        second_player = Player(
            second["Player"],
            second["Team"],
            second["PTS"],
            second["TRB"],
            second["AST"]
        )

        col1, col2 = st.columns(2)

        # First player statistics
        with col1:
            st.subheader(first_player.name)
            st.write("Team:", first_player.team)
            st.metric("Points", first_player.points)
            st.metric("Rebounds", first_player.rebounds)
            st.metric("Assists", first_player.assists)

        # Second player statistics
        with col2:
            st.subheader(second_player.name)
            st.write("Team:", second_player.team)
            st.metric("Points", second_player.points)
            st.metric("Rebounds", second_player.rebounds)
            st.metric("Assists", second_player.assists)

        # Player comparison chart
        st.subheader("Player Comparison Chart")

        comparison = pd.DataFrame({
            first_player.name: [
                first_player.points,
                first_player.rebounds,
                first_player.assists
            ],
            second_player.name: [
                second_player.points,
                second_player.rebounds,
                second_player.assists
            ]
        }, index=["Points", "Rebounds", "Assists"])

        st.bar_chart(comparison, stack=False)

# Data source
st.caption("Data source: Basketball-Reference.com")
