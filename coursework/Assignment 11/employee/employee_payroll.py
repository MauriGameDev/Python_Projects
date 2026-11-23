from commission_employee import CommissionEmployee
from employee import Employee
from hourly_employee import HourlyEmployee
from salary_employee import SalaryEmployee


def load_employees():
    # Pay and hours cover one year for every employee.
    employees = [
        HourlyEmployee("Nick DeFalco", "Sales", 25, 2080),
        SalaryEmployee("Applejack Johnson", "Sales", 44000),
        SalaryEmployee("Mario Dubois", "Sales", 77200),
        SalaryEmployee("Anthony Jo", "Engineering", 98000),
        Employee("Stephanie Johnson", "Engineering", 31200),
        CommissionEmployee("Dominic Togo", "Maintenance", 20000,
                           450000, 0.10),
        HourlyEmployee("Christina Gonzalez", "Maintenance", 19.80, 2080),
        HourlyEmployee("Geoffrey Dav", "HR", 65, 2080)
    ]
    return employees


def main():
    employees = load_employees()

    # Group the loaded list by each employee's department.
    employee_dict = {}
    for emp in employees:
        if emp.department not in employee_dict:
            employee_dict[emp.department] = []
        employee_dict[emp.department].append(emp)

    for department, emp_list in employee_dict.items():
        print(f"Department: {department}")
        total_payroll = 0.0
        for emp in emp_list:
            pay = emp.calculate_pay()
            print(f"    {emp}: ${pay:.2f}")
            total_payroll += pay
            # Only commission employees have this additional method.
            if isinstance(emp, CommissionEmployee):
                print(f"        {emp.commission_breakdown()}")
        print(f"Total Payroll: ${total_payroll:.2f}\n")


if __name__ == "__main__":
    main()
