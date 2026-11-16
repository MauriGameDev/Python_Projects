#Client program that creates and displays a Pet object.
from pet import Pet


def main():
    name = input("Enter the name of the pet: ")
    animal_type = input("Enter the type of animal: ")

    while True:
        try:
            age = int(input("Enter the age of the pet: "))
            if age >= 0:
                break
            print("Please enter an age of 0 or greater.")
        except ValueError:
            print("Please enter a whole number for age.")

    pet = Pet(name, animal_type, age)
    print("Here is the data that you entered:")
    print(pet)


if __name__ == "__main__":
    main()