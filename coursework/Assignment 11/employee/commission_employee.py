from employee import Employee


class CommissionEmployee(Employee):
    def __init__(self, name, department, base_pay, sales, commission_rate):
        super().__init__(name, department, base_pay)
        self.sales = sales
        self.commission_rate = commission_rate

    def calculate_pay(self):
        return super().calculate_pay() + self.sales * self.commission_rate

    def commission_breakdown(self):
        commission = self.sales * self.commission_rate
        total = self.calculate_pay()
        percentage = 0.0
        if total != 0:
            percentage = commission / total * 100
        return (f"Base ${self.annual_pay:.2f} + "
                f"Commission ${commission:.2f} "
                f"({percentage:.1f}% of earnings)")

    def __str__(self):
        return f"{super().__str__()} (Commission Employee)"
