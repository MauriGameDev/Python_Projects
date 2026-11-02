
# List containing all twelve months.
MONTH_NAMES = [
    'January', 'February', 'March', 'April',
    'May', 'June', 'July', 'August',
    'September', 'October', 'November', 'December'
]


def main():
    # Ask the user to enter a date.
    date = input('Enter a date in the format mm/dd/yyyy: ')

    # Convert the date to a readable format.
    result = parse_date(date)

    # Display the result if the date is valid.
    if result is not None:
        print(result)


def parse_date(date):
    # Remove extra whitespace and separate the date.
    parts = date.strip().split('/')

    # Check that the date contains three parts.
    if len(parts) != 3:
        print('Error: Date must be in mm/dd/yyyy format with slashes.')
        return None

    # Assign the month, day, and year.
    month_text, day_text, year_text = parts

    # Check that all components contain digits.
    if (not month_text.isdigit() or
            not day_text.isdigit() or
            not year_text.isdigit()):
        print('Error: Date must contain only numbers and slashes.')
        return None

    # Check the lengths of the date components.
    if (len(month_text) > 2 or len(month_text) == 0 or
            len(day_text) > 2 or len(day_text) == 0 or
            len(year_text) != 4):
        print('Error: Date must be in mm/dd/yyyy format.')
        return None

    # Convert the strings to integers.
    month = int(month_text)
    day = int(day_text)
    year = int(year_text)

    # Validate the month.
    if month < 1 or month > 12:
        print('Error: Month must be between 1 and 12.')
        return None

    # Validate the day.
    if day < 1 or day > 31:
        print('Error: Day must be between 1 and 31.')
        return None

    # Validate the year.
    if year < 1:
        print('Error: Year must be greater than 0.')
        return None

    # Get the month name using list indexing.
    month_name = MONTH_NAMES[month - 1]

    # Create the formatted date.
    formatted_date = f'{month_name} {day}, {year_text}'

    return formatted_date


# Run the main function.
if __name__ == '__main__':
    main()
