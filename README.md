# Habit Tracker Application

This is a simple, command-line habit tracker developed using Python. It allows users to create, manage, and analyze their habits. The application uses Object-Oriented Programming (OOP) for the core habit logic and Functional Programming for data analytics. All habit data is stored in an SQLite database.

## Installation

1.  Ensure you have Python 3.7 or later installed.
2.  All required libraries are built into Python, so no external installation is needed.

## Usage

Run the application from your terminal:

```bash
python main.py
```

The application will present an interactive menu with the following options:

* **Create Habit:** Define a new habit with a name and a daily or weekly periodicity.
* **Complete Habit:** Mark a habit as completed for the current day.
* **Analyze Habits:** Access a submenu for various data analysis functions.
* **Delete Habit:** Remove an existing habit.
* **Exit:** Close the application.

## Testing

The project includes a suite of unit tests to ensure its functionality. To run the tests, execute the following command from the project directory:

```bash
python test_tracker.py
```

## Project Structure

* `main.py`: The main application file with the command-line interface.
* `habit.py`: Defines the `Habit` class.
* `analytics.py`: Contains functional programming-based analytics functions.
* `database.py`: Manages all interactions with the SQLite database.
* `test_tracker.py`: The unit test suite.

