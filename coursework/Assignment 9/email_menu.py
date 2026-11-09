#Look up, add, change, and delete email addresses saved with pickle.

import os
import pickle

LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5
# Keep the data file beside this script, regardless of the working folder.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(SCRIPT_DIR, 'email.dat')


def main():
    #Load the emails, run the menu loop, and save after each change.
    emails = load_emails()
    choice = 0

    while choice != QUIT:
        choice = get_user_choice()

        if choice == LOOK_UP:
            look_up(emails)
        elif choice == ADD:
            add(emails)
            save_emails(emails)
        elif choice == CHANGE:
            change(emails)
            save_emails(emails)
        elif choice == DELETE:
            delete(emails)
            save_emails(emails)

    print('Goodbye.')


def load_emails():
       #Load and return the saved emails dictionary (or an empty one).
    try:
        with open(FILENAME, 'rb') as input_file:
            emails = pickle.load(input_file)
    except FileNotFoundError:
        emails = {}
    except EOFError:
        emails = {}

    return emails


def get_user_choice():
      #Display the menu and return a validated choice.
    print('\nMenu')
    print('------------------------------------------')
    print('1. Look up an email address')
    print('2. Add a new name and email address')
    print('3. Change an existing email address')
    print('4. Delete a name and email address')
    print('5. Quit the program')

    while True:
        try:
            choice = int(input('\nEnter your choice: '))
            if LOOK_UP <= choice <= QUIT:
                return choice
            print('Enter a number from 1 through 5.')
        except ValueError:
            print('Enter a number from 1 through 5.')


def look_up(emails):
    #Print the email address for a name the user enters, if found.
    name = input('Enter a name: ').strip()
    if name in emails:
        print('Name:', name)
        print('Email:', emails.get(name))
    else:
        print('The specified name was not found.')


def add(emails):
    #Add a new name/address pair if the name isn't already present.
    name = input('Enter name: ').strip()
    if name == '':
        print('Name cannot be empty.')
    elif name in emails:
        print('That name already exists.')
    else:
        address = input('Enter email address: ').strip()
        if address == '':
            print('Email address cannot be empty.')
        else:
            emails[name] = address
            print('Name and address have been added.')


def change(emails):
    #Update the address for an existing name.
    name = input('Enter name: ').strip()
    if name in emails:
        address = input('Enter the new address: ').strip()
        if address == '':
            print('Email address cannot be empty.')
        else:
            emails[name] = address
            print('Information updated.')
    else:
        print('The specified name was not found.')


def delete(emails):
    #Remove a name/address pair.
    name = input('Enter name: ').strip()
    if name in emails:
        del emails[name]
        print('Information deleted.')
    else:
        print('The specified name was not found.')


def save_emails(emails):
    #Pickle the emails dictionary to FILENAME.
    try:
        with open(FILENAME, 'wb') as output_file:
            pickle.dump(emails, output_file)
        print('Email addresses saved.')
    except OSError:
        print('The email addresses could not be saved.')


if __name__ == '__main__':
    main()
