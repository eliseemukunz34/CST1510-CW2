import pandas as pd
import streamlit as st
from data_loader import load_data
from auth import register_user, login_user
from player import Player
from database import create_database
from team import Team
from favourites import (
    add_favourite,
    get_favourites,
    update_favourite,
    delete_favourite
)

# Page setup
st.set_page_config(
    page_title="Basketball Dashboard",
    layout="wide"
)

# Initialise database
create_database()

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

# Current logged-in user
current_user = st.session_state.username

# Logout
st.sidebar.write("Welcome,", current_user)

if st.sidebar.button("Logout"):
    st.session_state.clear()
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

team = st.sidebar.selectbox(
    "Select Team", teams
)

positions = ["All"] + sorted(data["Pos"].unique().tolist())

position = st.sidebar.selectbox(
    "Select Position", positions
)

# Search by player name
if search != "":
    data = data[
        data["Player"].str.contains(
            search,
            case=False,
            regex=False,
            na=False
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

    top_players = data.sort_values(
        "PTS", ascending=False
    )

    top_players = top_players.head(10)

    st.bar_chart(
        top_players.set_index("Player")["PTS"]
    )

# Player comparison
st.divider()
st.header("Compare Players")

player_names = sorted(
    players["Player"].unique().tolist()
)

if len(player_names) < 2:
    st.warning("At least two players are needed for comparison.")

else:

    player1 = st.selectbox(
        "Select First Player",
        player_names
    )

    player2 = st.selectbox(
        "Select Second Player",
        player_names,
        index=1
    )

    # Check if the same player is selected
    if player1 == player2:
        st.warning("Please select two different players.")

    else:

        first = players[
            players["Player"] == player1
        ].iloc[0]

        second = players[
            players["Player"] == player2
        ].iloc[0]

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

            st.metric(
                "Points", first_player.points
            )

            st.metric(
                "Rebounds", first_player.rebounds
            )

            st.metric(
                "Assists", first_player.assists
            )

        # Second player statistics
        with col2:

            st.subheader(second_player.name)
            st.write("Team:", second_player.team)

            st.metric(
                "Points", second_player.points
            )

            st.metric(
                "Rebounds", second_player.rebounds
            )

            st.metric(
                "Assists", second_player.assists
            )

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

# ==========================================
# TEAM ANALYSIS
# ==========================================

st.divider()
st.header("Team Analysis")

# Get available teams
team_names = sorted(
    players["Team"].dropna().unique().tolist()
)

if team_names:

    selected_team = st.selectbox(
        "Select Team for Analysis",
        team_names
    )

    # Get players belonging to the selected team
    team_data = players[
        players["Team"] == selected_team
    ]

    # Create Team object
    team_object = Team(selected_team, team_data)

    st.subheader(selected_team + " Statistics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Player Records",
            team_object.total_players()
        )

    with col2:
        st.metric(
            "Average Player Points",
            team_object.average_points()
        )

    with col3:
        st.metric(
            "Average Player Rebounds",
            team_object.average_rebounds()
        )

    with col4:
        st.metric(
            "Average Player Assists",
            team_object.average_assists()
        )

    # Display top scorer
    st.write(
        "Top Scorer:",
        team_object.top_scorer()
    )

    # Display team scoring chart
    st.subheader("Team Scoring Chart")

    team_scorers = team_data.sort_values(
        "PTS", ascending=False
    )

    st.bar_chart(
        team_scorers.set_index("Player")["PTS"]
    )

    # Display team players
    st.subheader("Team Players")

    st.dataframe(
        team_data[
            ["Player", "Pos", "PTS", "TRB", "AST"]
        ]
    )

else:
    st.warning("No teams available.")
# ==========================================
# FAVOURITE PLAYERS - CRUD
# ==========================================

st.divider()
st.header("My Favourite Players")

# Display success messages after rerun
if "favourite_message" in st.session_state:

    st.success(
        st.session_state.pop("favourite_message")
    )

# CREATE - Add favourite player
st.subheader("Add Favourite Player")

if player_names:

    selected_player = st.selectbox(
        "Select Favourite Player",
        player_names
    )

    note = st.text_input(
        "Player Note",
        placeholder="Why is this your favourite player?",
        max_chars=500
    )

    if st.button("Add Favourite"):

        if add_favourite(
            current_user,
            selected_player,
            note
        ):

            st.success(
                "Favourite player added successfully."
            )

        else:

            st.error(
                "Unable to add favourite. Player may already be saved."
            )

else:
    st.warning("No players available.")


# READ - Display saved favourite players
st.subheader("Saved Favourite Players")

saved_players = get_favourites(current_user)

st.metric(
    "Total Favourite Players",
    len(saved_players)
)

if saved_players:

    favourites_table = pd.DataFrame(
        saved_players,
        columns=["Player", "Note"]
    )

    st.dataframe(favourites_table)

    # Manage saved favourites
    st.subheader("Manage Favourite Players")

    favourite_names = favourites_table[
        "Player"
    ].tolist()

    selected_favourite = st.selectbox(
        "Select Saved Favourite",
        favourite_names
    )

    # Find existing note
    existing_note = favourites_table[
        favourites_table["Player"] == selected_favourite
    ]["Note"].iloc[0]

    # Edit existing note
    new_note = st.text_input(
        "Edit Player Note",
        value=existing_note,
        max_chars=500,
        key=f"edit_{current_user}_{selected_favourite}"
    )

    update_col, delete_col = st.columns(2)

    # UPDATE - Change favourite player note
    with update_col:

        if st.button("Update Favourite"):

            if update_favourite(
                current_user,
                selected_favourite,
                new_note
            ):

                st.session_state.favourite_message = (
                    "Favourite player updated successfully."
                )

                st.rerun()

            else:

                st.error(
                    "Unable to update favourite player."
                )

    # DELETE - Remove favourite player
    with delete_col:

        confirm_delete = st.checkbox(
            "Confirm deletion",
            key=f"delete_{current_user}_{selected_favourite}"
        )

        if st.button(
            "Delete Favourite",
            disabled=not confirm_delete
        ):

            if delete_favourite(
                current_user,
                selected_favourite
            ):

                st.session_state.favourite_message = (
                    "Favourite player deleted successfully."
                )

                st.rerun()

            else:

                st.error(
                    "Unable to delete favourite player."
                )

else:

    st.info("You have no favourite players yet.")


# Data source
st.divider()
st.caption("Data source: Basketball-Reference.com")