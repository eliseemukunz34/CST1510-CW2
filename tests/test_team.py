
import pandas as pd
from team import Team


# Create sample team data for testing
def sample_team():

    data = pd.DataFrame({
        "Player": ["Player A", "Player B"],
        "Team": ["LAL", "LAL"],
        "PTS": [20.0, 30.0],
        "TRB": [6.0, 10.0],
        "AST": [4.0, 8.0]
    })

    return Team("LAL", data)


# Test total players
def test_total_players():
    team = sample_team()

    assert team.total_players() == 2


# Test average points
def test_average_points():
    team = sample_team()

    assert team.average_points() == 25.0


# Test average rebounds
def test_average_rebounds():
    team = sample_team()

    assert team.average_rebounds() == 8.0


# Test average assists
def test_average_assists():
    team = sample_team()

    assert team.average_assists() == 6.0


# Test top scorer
def test_top_scorer():
    team = sample_team()

    assert team.top_scorer() == "Player B"


# Test empty team
def test_empty_team():

    data = pd.DataFrame(
        columns=["Player", "Team", "PTS", "TRB", "AST"]
    )

    team = Team("LAL", data)

    assert team.total_players() == 0
    assert team.top_scorer() is None
