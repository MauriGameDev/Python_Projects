#Client program for entering a patient and their procedures
from patient import Patient
from procedure import Procedure


def create_patient():
    #Prompt for patient details and return a Patient object
    print("Enter patient information:")
    first_name = input("First Name: ")
    middle_name = input("Middle Name: ")
    last_name = input("Last Name: ")
    address = input("Address: ")
    city = input("City: ")
    state = input("State: ")
    zip_code = input("ZIP: ")
    phone = input("Phone: ")
    emergency_contact = input("Emergency Contact: ")
    emergency_phone = input("Emergency Phone: ")

    patient = Patient(first_name, middle_name, last_name, address, city,
                      state, zip_code, phone, emergency_contact,
                      emergency_phone)
    return patient


def create_procedure():
    #Prompt for procedure details and validate a positive charge
    print("\nEnter procedure information:")
    description = input("Procedure: ")
    date = input("Date: ")
    practitioner = input("Practitioner: ")

    while True:
        try:
            charge = float(input("Charge: "))
            if charge > 0:
                break
            print("Please enter a positive number for charge.")
        except ValueError:
            print("Please enter a valid number for charge.")

    procedure = Procedure(description, date, practitioner, charge)
    return procedure


def print_procedure(procedure):
    #Receive a Procedure object and display it using its methods
    print(procedure)


def main():
    patient = create_patient()

    procedures = []
    print("\nAdd one or more procedures (enter 'n' to stop).")
    while True:
        answer = input("Add a procedure? (y/n): ").strip().lower()
        if answer == 'n':
            break
        if answer == 'y':
            procedures.append(create_procedure())
        else:
            print("Please enter y or n.")

    print("\nPatient and Procedure Information:")
    print(patient)

    total = 0.0
    for procedure in procedures:
        print()
        print_procedure(procedure)
        total += procedure.get_charge()

    print(f"\nTotal Charges: {total:.2f}")


if __name__ == "__main__":
    main()
