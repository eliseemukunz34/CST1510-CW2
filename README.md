
# Basketball Statistics Dashboard

## Module

CST1510 - Coursework 2

## Project Description

The Basketball Statistics Dashboard is an interactive
application developed using Python and Streamlit.

The application uses NBA player statistics from the
2024-2025 regular season. Users can explore basketball
statistics, compare players, analyse teams and manage
their personal favourite players.

The application includes user authentication, SQLite
database storage, object-oriented programming, data
visualisation and automated testing.

## Features

### User Authentication

- User registration
- Secure password hashing using bcrypt
- User login and logout
- Password validation
- Protected dashboard
- Session management

### Player Statistics

- Search for basketball players
- Filter players by team
- Filter players by position
- Display player statistics
- Top 10 scorers chart
- Compare two basketball players
- Player comparison chart

### Team Analysis

- Select an NBA team
- Display total player records
- Calculate average player points
- Calculate average player rebounds
- Calculate average player assists
- Identify the team's top scorer
- Display team scoring charts
- View team player statistics

### Favourite Players

- Add favourite players
- View saved favourite players
- Add personal notes
- Update existing notes
- Delete favourite players
- Prevent duplicate favourites
- Separate favourite players by user account

## Technologies Used

- Python
- Streamlit
- Pandas
- SQLite
- Bcrypt
- Pytest
- Git
- GitHub

## Dataset

The dataset contains 569 player records from the NBA
2024-2025 regular season.

The dataset includes player names, teams, positions,
points, rebounds, assists and other basketball statistics.

Source:

https://www.basketball-reference.com/leagues/NBA_2025_per_game.html

## Project Structure

```text
CST1510-CW2/
|
|-- app.py
|-- auth.py
|-- database.py
|-- data_loader.py
|-- favourites.py
|-- player.py
|-- team.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- data/
|   |-- players.csv
|
|-- tests/
    |-- test_auth.py
    |-- test_data_loader.py
    |-- test_favourites.py
    |-- test_team.py
```

## File Descriptions

| File | Description |
|---|---|
| app.py | Main Streamlit dashboard |
| auth.py | User registration and authentication |
| database.py | SQLite database initialisation |
| data_loader.py | Loads and cleans CSV data |
| favourites.py | Favourite player CRUD operations |
| player.py | Player class and attributes |
| team.py | Team class and statistical calculations |
| players.csv | NBA basketball dataset |
| test_auth.py | Authentication tests |
| test_data_loader.py | Dataset tests |
| test_favourites.py | CRUD and user isolation tests |
| test_team.py | Team class tests |
| requirements.txt | Required Python libraries |
| .gitignore | Excludes local and unnecessary files |
| README.md | Installation and user documentation |

## Installation

Python 3.14 was used to develop and test this project.

### 1. Clone the Repository

```bash
git clone https://github.com/eliseemukunz34/CST1510-CW2.git
```

### 2. Open the Project Folder

```bash
cd CST1510-CW2
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Initialise the Database

```bash
python database.py
```

The application also initialises the database when started.

## Running the Application

Run the following command:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal:

http://localhost:8501

## How to Use the Application

1. Register a new account.
2. Log in using your username and password.
3. Search and filter basketball players.
4. Explore player statistics and scoring charts.
5. Compare two basketball players.
6. Select a team to view team statistics.
7. Add players to your favourites.
8. Update or delete saved favourite players.
9. Log out when finished.

## Object-Oriented Programming

The application uses two main classes:

### Player Class

Stores individual basketball player information,
including name, team, points, rebounds and assists.

### Team Class

Stores team information and provides methods for
calculating average statistics, counting player records
and identifying the highest scorer.

## Database

The application uses SQLite to store user accounts
and favourite players.

Favourite players support CRUD operations:

- Create: Add a favourite player.
- Read: Display saved favourite players.
- Update: Modify a player's note.
- Delete: Remove a favourite player.

## Security

The application includes the following security features:

- Password hashing using bcrypt
- Password salting
- Password verification
- Parameterised SQL queries
- Password length validation
- Protected dashboard access
- Streamlit session state
- User-specific favourite players

The local users.db database is excluded from Git
using the .gitignore file.

## Automated Testing

The application uses Pytest for automated testing.

Run all tests using:

```bash
python -m pytest -v
```

### Test Results

| Test Category | Passed |
|---|---:|
| Authentication | 4 |
| Data Handling | 4 |
| Favourite Players | 6 |
| Team Class | 6 |
| Total | 20 |

Latest local test results:

- Total tests: 20
- Passed: 20
- Failed: 0
- Execution time: 2.92 seconds
- Success rate: 100%

## Deployment

The application can be run locally using Streamlit.

A deployed application URL will be added after
successful deployment to Streamlit Community Cloud.

## References

- Python: https://docs.python.org/3/
- Streamlit: https://docs.streamlit.io/
- Pandas: https://pandas.pydata.org/docs/
- SQLite: https://www.sqlite.org/docs.html
- Bcrypt: https://pypi.org/project/bcrypt/
- Pytest: https://docs.pytest.org/
- Basketball Reference: https://www.basketball-reference.com/
