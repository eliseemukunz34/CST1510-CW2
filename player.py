from data_loader import load_data


class Player:

    # Store player information
    def __init__(self, name, team, points, rebounds, assists):
        self.name = name
        self.team = team
        self.points = points
        self.rebounds = rebounds
        self.assists = assists

    # Display player statistics
    def show_stats(self):
        print("Player:", self.name)
        print("Team:", self.team)
        print("Points:", self.points)
        print("Rebounds:", self.rebounds)
        print("Assists:", self.assists)


# Test the Player class
if __name__ == "__main__":

    data = load_data()

    row = data.iloc[0]

    player1 = Player(
        row["Player"],
        row["Team"],
        row["PTS"],
        row["TRB"],
        row["AST"]
    )

    player1.show_stats()