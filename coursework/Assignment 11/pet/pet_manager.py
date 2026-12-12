from bird import Bird
from cat import Cat
from dog import Dog


def print_menu():
    print("Pet Menu")
    print("1. Add Dog")
    print("2. Add Cat")
    print("3. Add Bird")
    print("4. Show All Pets")
    print("5. Exit")


def get_pet_name(pet_type):
    name = input(f"Enter {pet_type}'s name: ").strip()
    while not name:
        print("Please enter a name.")
        name = input(f"Enter {pet_type}'s name: ").strip()
    return name


def main():
    pets = []

    while True:
        print_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            pets.append(Dog(get_pet_name("dog")))
        elif choice == "2":
            pets.append(Cat(get_pet_name("cat")))
        elif choice == "3":
            pets.append(Bird(get_pet_name("bird")))
        elif choice == "4":
            print("\nYour Pets:")
            if not pets:
                print("No pets have been added yet.")
            for pet in pets:
                print(f"{pet} says {pet.speak()}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 through 5.")
        print()


if __name__ == "__main__":
    main()
