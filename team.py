class Team:

    # Store team information
    def __init__(self, name, players):
        self.name = name
        self.players = players

    # Count player records
    def total_players(self):
        return len(self.players)

    # Calculate average points
    def average_points(self):
        return round(self.players["PTS"].mean(), 2)

    # Calculate average rebounds
    def average_rebounds(self):
        return round(self.players["TRB"].mean(), 2)

    # Calculate average assists
    def average_assists(self):
        return round(self.players["AST"].mean(), 2)

    # Find the highest scorer
    def top_scorer(self):
        if self.players.empty:
            return None

        return self.players.loc[
            self.players["PTS"].idxmax(), "Player"
        ]