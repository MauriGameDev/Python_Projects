from employee import Employee


class SalaryEmployee(Employee):
    def __init__(self, name, department, annual_salary):
        super().__init__(name, department, annual_salary)

    def calculate_pay(self):
        return super().calculate_pay()

    def __str__(self):
        return f"{super().__str__()} (Salaried Employee)"
