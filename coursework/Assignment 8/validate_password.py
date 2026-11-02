
# Minimum number of characters required.
MIN_PASSWORD_LENGTH = 8


def main():
    # Ask the user to enter a password.
    password = input('Enter a password: ')

    # Check whether the password meets the requirements.
    if validate_password(password):
        print('Password is valid.')
    else:
        print('Password is invalid.')


def validate_password(password):
    # Check the minimum password length.
    if len(password) < MIN_PASSWORD_LENGTH:
        print('Password must be at least 8 characters long.')
        return False

    # Check that only letters and digits are used.
    if not password.isalnum():
        print('Password may contain only letters and digits.')
        return False

    # Create Boolean variables for each requirement.
    has_upper = False
    has_lower = False
    has_digit = False

    # Examine each character in the password.
    for char in password:
        if char.isupper():
            has_upper = True

        if char.islower():
            has_lower = True

        if char.isdigit():
            has_digit = True

    # Check whether all three character types are present.
    if not (has_upper and has_lower and has_digit):
        print('Password must contain at least one uppercase '
              'letter, one lowercase letter, and one digit.')
        return False

    return True


# Run the main function.
if __name__ == '__main__':
    main()
