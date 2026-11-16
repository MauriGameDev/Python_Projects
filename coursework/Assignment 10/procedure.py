#Procedure class for Assignment 10
class Procedure:
    # Initializer
    def __init__(self, description, date, practitioner, charge):
        self.__description = description
        self.__date = date
        self.__practitioner = practitioner
        self.__charge = charge

    # Accessor (getter) methods
    def get_description(self):
        return self.__description

    def get_date(self):
        return self.__date

    def get_practitioner(self):
        return self.__practitioner

    def get_charge(self):
        return self.__charge

    # Mutator (setter) methods
    def set_description(self, description):
        self.__description = description

    def set_date(self, date):
        self.__date = date

    def set_practitioner(self, practitioner):
        self.__practitioner = practitioner

    def set_charge(self, charge):
        if charge <= 0:
            raise ValueError("Charge must be greater than 0.")
        self.__charge = charge

    # String representation (always last)
    def __str__(self):
        return (f"Procedure: {self.__description}\n"
                f"Date: {self.__date}\n"
                f"Practitioner: {self.__practitioner}\n"
                f"Charge: {self.__charge:.2f}")
