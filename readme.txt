Bikeshare Data Analysis Project
================================

This project analyzes US bikeshare data for three major cities: Chicago, New York City, and Washington.

Project Files:
--------------
- bikeshare.py: Main Python script containing all analysis code
- chicago.csv: Bikeshare data for Chicago
- new_york_city.csv: Bikeshare data for New York City
- washington.csv: Bikeshare data for Washington

Python Environment Setup:
-------------------------
A virtual environment has been created with all necessary dependencies.

Installed packages:
- pandas 2.3.3
- numpy 2.3.5
- python-dateutil 2.9.0
- pytz 2025.2

How to Run:
-----------
Option 1 (Easiest - Using the run script):
1. Navigate to the project directory in your terminal
2. Run: ./run_bikeshare.sh
   (This automatically activates the virtual environment and runs the script)

Option 2 (Manual):
1. Navigate to the project directory in your terminal
2. Activate the virtual environment:
   - On macOS/Linux: source venv/bin/activate
   - On Windows: venv\Scripts\activate
3. Run the command: python bikeshare.py
4. When done, deactivate the environment: deactivate

Option 3 (Without activating environment):
1. Navigate to the project directory
2. Run: venv/bin/python bikeshare.py

Using the Application:
----------------------
After starting the script, follow the interactive prompts to:
1. Select a city (Chicago, New York City, or Washington)
2. Choose a month filter (all, or January through June)
3. Choose a day of week filter (all, or Monday through Sunday)
4. View the computed statistics
5. Optionally view raw data 5 rows at a time
6. Choose whether to restart the analysis or exit

Features:
---------
- Robust input validation with case-insensitive handling
- Descriptive statistics on:
  * Most popular times of travel (month, day, hour)
  * Most popular stations and trips
  * Trip duration (total and average)
  * User information (types, gender, birth years)
- Interactive raw data display
- Proper error handling for missing data columns (Gender and Birth Year not available for Washington)

References:
-----------
- Pandas documentation: https://pandas.pydata.org/docs/
- Python datetime documentation: https://docs.python.org/3/library/datetime.html
- Udacity Data Science Nanodegree course materials

Notes:
------
All code was developed following Python best practices including:
- Descriptive variable names
- Comprehensive docstrings
- Appropriate data types and structures
- Error handling with try/except blocks
- User-friendly prompts and output formatting

