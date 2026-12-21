# Basketball Statistics Dashboard

## Module

CST1510 - Coursework 2

## Project Description

The Basketball Statistics Dashboard is a web application
developed using Python and Streamlit. It uses NBA player
statistics from the 2024-2025 regular season.

The application allows users to register accounts, search
for basketball players, filter statistics, compare players,
analyse teams and manage their favourite players.

The project demonstrates object-oriented programming,
database management, data analysis, user authentication,
CRUD operations, automated testing and web application
development.

## Live Application

The application is deployed using Streamlit Community Cloud.

Live website:
https://basketball-statistics-cst1510.streamlit.app

GitHub repository:
https://github.com/eliseemukunz34/CST1510-CW2

Users can access the application through their web browser
without installing Python or downloading the source code.

## Features

### User Authentication

- User registration
- User login and logout
- Secure password hashing using bcrypt
- Password validation
- Duplicate username prevention
- Session management

### Player Statistics

- Search for basketball players
- Filter players by team
- Filter players by position
- Display player statistics
- Display total player records
- Top 10 scorers chart

### Player Comparison

- Select and compare two different players
- Display player names and teams
- Compare points, rebounds and assists
- Interactive player comparison chart
- Prevent comparison of the same player

### Team Analysis

- Select an NBA team
- Display team player records
- Calculate average player points
- Calculate average player rebounds
- Calculate average player assists
- Identify the highest-scoring player

### Favourite Players

Users can manage their own favourite basketball players
using CRUD operations.

- Create: Add a favourite player and personal note
- Read: View saved favourite players
- Update: Edit an existing player note
- Delete: Remove a favourite player
- Prevent duplicate favourite players
- Confirm deletion before removing a player
- Keep favourite players separate for each user

## Technologies Used

- Python
- Streamlit
- Pandas
- SQLite
- Bcrypt
- Pytest
- Git
- GitHub
- Streamlit Community Cloud

## Dataset

The dataset contains 569 player records from the NBA
2024-2025 regular season.

The dataset includes basketball statistics such as:

- Player name
- Team
- Position
- Points
- Rebounds
- Assists

The dataset is stored locally in CSV format and loaded
using Pandas.

Data source:
https://www.basketball-reference.com/leagues/NBA_2025_per_game.html

## Object-Oriented Programming

The application uses two main classes to organise player
and team information.

### Player Class

The Player class is implemented in player.py.

It stores the following player information:

- Name
- Team
- Points
- Rebounds
- Assists

The class uses a constructor to initialise player
attributes and a method to display player statistics.

Player objects are used within the dashboard to display
and compare individual basketball players.

### Team Class

The Team class is implemented in team.py.

It stores a team name and its associated player records.

The class contains the following methods:

- total_players()
- average_points()
- average_rebounds()
- average_assists()
- top_scorer()

These methods are used to calculate and display team
statistics within the dashboard.

## Database

The application uses SQLite to store user information
and favourite players.

The database is automatically initialised when the
application starts.

### Users Table

The users table stores:

- User ID
- Username
- Hashed password

Usernames must be unique, and passwords are hashed
using bcrypt before being stored.

### Favourites Table

The favourites table stores user-specific favourite
players and personal notes.

Each user can create, read, update and delete their
own favourite player records.

SQL parameterised queries are used to help prevent
SQL injection.

The users.db file is excluded from Git using .gitignore
to avoid uploading user account information.

## Project Structure

```text
CST1510-CW2/
│
├── app.py
├── auth.py
├── database.py
├── data_loader.py
├── favourites.py
├── player.py
├── team.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── players.csv
│
└── tests/
    ├── test_auth.py
    ├── test_data_loader.py
    ├── test_favourites.py
    └── test_team.py
```

### File Descriptions

| File | Description |
|---|---|
| app.py | Main Streamlit dashboard |
| auth.py | User registration and authentication |
| database.py | Creates the SQLite database |
| data_loader.py | Loads and cleans the dataset |
| favourites.py | Favourite player CRUD operations |
| player.py | Player class and statistics |
| team.py | Team class and statistical calculations |
| data/players.csv | NBA player dataset |
| test_auth.py | Authentication tests |
| test_data_loader.py | Dataset tests |
| test_favourites.py | CRUD and user isolation tests |
| test_team.py | Team class tests |
| requirements.txt | Required Python libraries |
| README.md | Project documentation |
| .gitignore | Files excluded from version control |

## Installation

Python 3.14 was used to develop and test this project.

### Step 1: Clone the Repository

```bash
git clone https://github.com/eliseemukunz34/CST1510-CW2.git
```

### Step 2: Open the Project Directory

```bash
cd CST1510-CW2
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Initialise the Database

```bash
python database.py
```

## Running the Application

Run the following command:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

The default local address is:

http://localhost:8501

Users can then register an account and log in to access
the dashboard.

## Automated Testing

Pytest was used to test the main components of the
application.

Run the automated tests using:

```bash
python -m pytest -v
```

### Authentication Tests

- Successful user registration
- Successful user login
- Incorrect password rejection
- Duplicate username prevention

### Dataset Tests

- Successful dataset loading
- Required dataset columns
- Player name validation
- Points validation

### Favourite Player Tests

- Add a favourite player
- Retrieve favourite players
- Update a favourite player
- Delete a favourite player
- Prevent duplicate favourite players
- User data isolation

### Team Class Tests

- Total number of players
- Average points calculation
- Average rebounds calculation
- Average assists calculation
- Highest-scoring player
- Empty team handling

## Test Results

| Test Category | Tests | Passed |
|---|---:|---:|
| Authentication | 4 | 4 |
| Dataset | 4 | 4 |
| Favourite Players | 6 | 6 |
| Team Class | 6 | 6 |
| Total | 20 | 20 |

All 20 automated tests passed successfully.

Test result:

```text
20 passed in 2.92s
```

Automated test pass rate: 100%.

## Manual Testing

The application was also tested manually after deployment
to Streamlit Community Cloud.

| Functionality | Result |
|---|---|
| User registration | Passed |
| User login | Passed |
| Player search | Passed |
| Team and position filtering | Passed |
| Player comparison | Passed |
| Team analysis | Passed |
| Add favourite player | Passed |
| Update favourite player | Passed |
| Delete favourite player | Passed |
| Logout and login | Passed |
| Online browser access | Passed |

All 11 manual online checks were completed successfully.

## Security

The application includes the following security measures:

- Password hashing using bcrypt
- Password length validation
- Unique usernames
- Parameterised SQL queries
- User-specific favourite player records
- Session-based authentication
- Logout functionality
- Database exclusion from GitHub

These measures help protect user information and prevent
unauthorised access to personal favourite player records.

## Version Control

Git and GitHub were used throughout the development
process to manage source code and track changes.

Separate commits were created for major development
stages, including:

- Dashboard implementation
- User authentication
- Automated testing
- Player class integration
- Favourite player CRUD operations
- Team class integration
- Team analysis dashboard
- Project documentation
- Online deployment documentation

## Deployment

The application was successfully deployed using
Streamlit Community Cloud.

Deployment configuration:

- Repository: CST1510-CW2
- Branch: main
- Main file: app.py
- Python version: 3.14

Live application:
https://basketball-statistics-cst1510.streamlit.app

## Limitations

- The dataset only covers the NBA 2024-2025 season.
- Player statistics are not updated in real time.
- The application requires an internet connection when
  accessed through the deployed website.
- SQLite data stored on Streamlit Community Cloud may
  be lost after a server restart or redeployment.
- Automated tests cover the main backend components
  but do not cover every possible user interface scenario.

## Future Improvements

Possible future improvements include:

- Adding live NBA statistics through an API
- Supporting multiple NBA seasons
- Adding player profile images
- Providing additional statistical comparisons
- Adding more interactive visualisations
- Implementing password recovery
- Using a persistent cloud database
- Adding more automated user interface tests
- Allowing users to download statistical reports

## Conclusion

The Basketball Statistics Dashboard was successfully
developed, tested and deployed as an interactive web
application.

The project demonstrates the practical use of Python,
object-oriented programming, data analysis, database
management, authentication and CRUD operations.

The application allows users to explore NBA statistics,
compare players, analyse teams and manage personal
favourite players.

All 20 automated tests passed successfully, and the
deployed application was manually tested to confirm
that its main features worked correctly.

This project helped me improve my understanding of
software development, problem-solving, testing,
version control and web application deployment.

## References

Basketball Reference:
https://www.basketball-reference.com/

Python Documentation:
https://docs.python.org/3/

Streamlit Documentation:
https://docs.streamlit.io/

Pandas Documentation:
https://pandas.pydata.org/docs/

SQLite Documentation:
https://www.sqlite.org/docs.html

Pytest Documentation:
https://docs.pytest.org/

Bcrypt:
https://pypi.org/project/bcrypt/

Git Documentation:
https://git-scm.com/doc
