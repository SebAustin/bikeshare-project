import time
import pandas as pd
import numpy as np

# Constants for data files and valid filter options
CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

VALID_CITIES = ['chicago', 'new york city', 'washington']
VALID_MONTHS = ['all', 'january', 'february', 'march', 'april', 'may', 'june']
VALID_DAYS = ['all', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
MONTH_NAMES = ['January', 'February', 'March', 'April', 'May', 'June']


def convert_seconds_to_readable(seconds):
    """
    Convert seconds to a readable hours, minutes, seconds format.
    
    Args:
        seconds (float): Time duration in seconds
        
    Returns:
        tuple: (hours, minutes, seconds) as integers
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return hours, minutes, secs


def get_user_input(prompt, valid_options, error_message):
    """
    Helper function to get and validate user input.
    
    Args:
        prompt (str): The prompt message to display to the user
        valid_options (list): List of valid input options
        error_message (str): Error message to display for invalid input
        
    Returns:
        str: Valid user input (lowercase and stripped)
    """
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in valid_options:
            return user_input
        else:
            print(error_message)


def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    
    # Get user input for city using helper function
    city = get_user_input(
        '\nWhich city would you like to explore? (Chicago, New York City, Washington)\n',
        VALID_CITIES,
        'Invalid input. Please enter one of: Chicago, New York City, or Washington.'
    )
    
    # Get user input for month using helper function
    month = get_user_input(
        '\nWhich month would you like to filter by? (all, January, February, March, April, May, June)\n',
        VALID_MONTHS,
        'Invalid input. Please enter one of: all, January, February, March, April, May, or June.'
    )
    
    # Get user input for day of week using helper function
    day = get_user_input(
        '\nWhich day of the week would you like to filter by? (all, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday)\n',
        VALID_DAYS,
        'Invalid input. Please enter one of: all, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, or Sunday.'
    )

    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    # Load data file into a dataframe
    df = pd.read_csv(CITY_DATA[city])

    # Convert the Start Time column to datetime (more efficient in one operation)
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    # Extract temporal features in a more efficient way
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour  # Extract hour here to avoid recalculating later

    # Filter by month if applicable
    if month != 'all':
        # Use the index of the months list to get the corresponding int
        month_num = VALID_MONTHS.index(month)  # index 0 is 'all', so January is at index 1
        # Filter by month to create the new dataframe
        df = df[df['month'] == month_num]

    # Filter by day of week if applicable
    if day != 'all':
        # Filter by day of week to create the new dataframe
        df = df[df['day_of_week'] == day.title()]
    
    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # Display the most common month
    common_month = df['month'].mode()[0]
    print('Most Common Month:', MONTH_NAMES[common_month - 1])

    # Display the most common day of week
    common_day = df['day_of_week'].mode()[0]
    print('Most Common Day of Week:', common_day)

    # Display the most common start hour (already extracted in load_data for efficiency)
    common_hour = df['hour'].mode()[0]
    print('Most Common Start Hour:', common_hour)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # Display most commonly used start station
    common_start_station = df['Start Station'].mode()[0]
    print('Most Common Start Station:', common_start_station)

    # Display most commonly used end station
    common_end_station = df['End Station'].mode()[0]
    print('Most Common End Station:', common_end_station)

    # Display most frequent combination of start station and end station trip
    df['trip'] = df['Start Station'] + ' --> ' + df['End Station']
    common_trip = df['trip'].mode()[0]
    print('Most Common Trip:', common_trip)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # Display total travel time using helper function
    total_travel_time = df['Trip Duration'].sum()
    hours, minutes, seconds = convert_seconds_to_readable(total_travel_time)
    print('Total Travel Time: {} hours, {} minutes, {} seconds'.format(hours, minutes, seconds))

    # Display mean travel time using helper function
    mean_travel_time = df['Trip Duration'].mean()
    mean_minutes, mean_seconds = int(mean_travel_time // 60), int(mean_travel_time % 60)
    print('Average Travel Time: {} minutes, {} seconds'.format(mean_minutes, mean_seconds))

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    user_types = df['User Type'].value_counts()
    print('User Types:\n', user_types)

    # Display counts of gender (not available for Washington)
    try:
        gender_counts = df['Gender'].value_counts()
        print('\nGender Breakdown:\n', gender_counts)
    except KeyError:
        print('\nGender data is not available for this city.')

    # Display earliest, most recent, and most common year of birth (not available for Washington)
    try:
        earliest_birth_year = int(df['Birth Year'].min())
        most_recent_birth_year = int(df['Birth Year'].max())
        most_common_birth_year = int(df['Birth Year'].mode()[0])
        print('\nBirth Year Statistics:')
        print('  Earliest Birth Year:', earliest_birth_year)
        print('  Most Recent Birth Year:', most_recent_birth_year)
        print('  Most Common Birth Year:', most_common_birth_year)
    except KeyError:
        print('\nBirth Year data is not available for this city.')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def display_raw_data(df):
    """
    Displays raw data 5 rows at a time upon user request.
    
    Args:
        df - Pandas DataFrame containing the filtered city data
    """
    row_index = 0
    while True:
        view_data = input('\nWould you like to view 5 rows of raw data? Enter yes or no.\n').strip().lower()
        if view_data != 'yes':
            break
        
        # Check if there are more rows to display
        if row_index >= len(df):
            print('\nNo more raw data to display.')
            break
        
        # Display 5 rows of data
        print('\n', df.iloc[row_index:row_index + 5])
        row_index += 5


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)
        
        # Display raw data if requested
        display_raw_data(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
