import pandas as pd

def load_data():
    data = pd.read_csv("data/players.csv")

    data = data[["Player", "Team", "Age", "Pos",
                 "G", "PTS", "TRB", "AST",
                 "STL", "BLK", "FG%"]]

    data = data.drop_duplicates()

    return data

if __name__ == "__main__":
    data = load_data()
    print(data.head())
    print("Total records:", len(data))