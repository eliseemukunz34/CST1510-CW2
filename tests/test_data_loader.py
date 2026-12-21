from data_loader import load_data


# Test that the dataset loads
def test_load_data():
    data = load_data()
    assert len(data) > 0


# Test important columns
def test_columns():
    data = load_data()

    assert "Player" in data.columns
    assert "Team" in data.columns
    assert "PTS" in data.columns
    assert "TRB" in data.columns
    assert "AST" in data.columns


# Test that player names are not missing
def test_player_names():
    data = load_data()

    assert data["Player"].isnull().sum() == 0


# Test that points are not negative
def test_points():
    data = load_data()

    assert (data["PTS"] >= 0).all()