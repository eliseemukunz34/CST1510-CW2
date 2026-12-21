# Basketball Statistics Dashboard

## Module
CST1510 - Coursework 2

## Project Description

This project is a basketball statistics dashboard developed using
Python and Streamlit. It uses NBA player statistics from the
2024-2025 season.

The application allows users to search for basketball players,
filter statistics, compare players and view scoring charts.

## Features

- User registration
- User login and logout
- Password hashing
- Search for basketball players
- Filter players by team
- Filter players by position
- Display player statistics
- Top 10 scorers chart
- Compare two players
- Player comparison chart
- Automated testing

## Technologies Used

- Python
- Streamlit
- Pandas
- SQLite
- Bcrypt
- Pytest
- Git and GitHub

## Dataset

The dataset contains 569 player records from the NBA
2024-2025 regular season.

Source:
https://www.basketball-reference.com/leagues/NBA_2025_per_game.html

## Project Structure

- app.py - Main dashboard application
- auth.py - User registration and login
- database.py - Creates the SQLite database
- data_loader.py - Loads and cleans the dataset
- data/players.csv - Basketball dataset
- tests/test_auth.py - Authentication tests
- tests/test_data_loader.py - Dataset tests
- requirements.txt - Required Python libraries
- README.md - Project documentation
- .gitignore - Files excluded from Git

## Installation

Python 3.14 was used to develop and test this project.

Install the required libraries:

```bash
pip install -r requirements.txt
```

Create the database:

```bash
python database.py
```

## Running the Application

Run the following command:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## Testing

Run the automated tests using:

```bash
python -m pytest -v
```

Eight automated tests were completed successfully.

## Conclusion

This project helped me improve my understanding of Python,
data analysis, databases, user authentication, testing
and application development.
