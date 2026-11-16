#Employee directory saved between runs with pickle

import pickle
from employee import Employee


DATA_FILE = 'employees.dat'


def load_employees():
    #Read the dictionary of Employee objects from the data file
    try:
        with open(DATA_FILE, 'rb') as input_file:
            employees = pickle.load(input_file)
    except (FileNotFoundError, EOFError):
        employees = {}
    return employees


def save_employees(employees):
    #Write the dictionary of Employee objects to the data file
    with open(DATA_FILE, 'wb') as output_file:
        pickle.dump(employees, output_file)


def show_menu():
    print("\nMenu")
    print("------------------------------------------")
    print("1. Look up an employee")
    print("2. Add a new employee")
    print("3. Change an existing employee")
    print("4. Delete an employee")
    print("5. Quit the program")
    print()


def look_up_employee(employees):
    #Find and display an employee using an ID number
    employee_id = input("Enter an employee ID number: ")
    if employee_id in employees:
        print(employees[employee_id])
    else:
        print("The specified ID number was not found")


def add_employee(employees):
    #Build an Employee and store it under the entered ID number
    name = input("Enter employee name: ")
    employee_id = input("Enter employee ID number: ")

    if employee_id in employees:
        print("That employee ID number already exists.")
    else:
        department = input("Enter employee department: ")
        title = input("Enter employee title: ")
        employees[employee_id] = Employee(name, employee_id,
                                          department, title)
        save_employees(employees)
        print("The new employee has been added.")


def change_employee(employees):
    #Update an existing Employee through its setter methods
    employee_id = input("Enter employee ID number: ")
    if employee_id in employees:
        employee = employees[employee_id]
        name = input("Enter the new name: ")
        department = input("Enter the new department: ")
        title = input("Enter the new title: ")
        employee.set_name(name)
        employee.set_department(department)
        employee.set_title(title)
        save_employees(employees)
        print("Employee information updated.")
    else:
        print("The specified ID number was not found")


def delete_employee(employees):
    #Remove an Employee from the dictionary
    employee_id = input("Enter employee ID number: ")
    if employee_id in employees:
        del employees[employee_id]
        save_employees(employees)
        print("Employee information deleted.")
    else:
        print("The specified ID number was not found")


def main():
    employees = load_employees()

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            look_up_employee(employees)
        elif choice == '2':
            add_employee(employees)
        elif choice == '3':
            change_employee(employees)
        elif choice == '4':
            delete_employee(employees)
        elif choice == '5':
            break
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
