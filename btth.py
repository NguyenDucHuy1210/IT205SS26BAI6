from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self, employee_id: str, name: str, base_salary: float):
        self.employee_id = employee_id
        self.name = name
        self.base_salary = base_salary

    @abstractmethod
    def calculate_salary(self) -> float:
        pass

    def display_info(self):
        print(f"Mã NV: {self.employee_id} | Tên: {self.name} | Lương thực nhận: {self.calculate_salary():,.0f} VNĐ")


class OfficeEmployee(Employee):
    def __init__(self, employee_id: str, name: str, base_salary: float, allowance: float):
        super().__init__(employee_id, name, base_salary)
        self.allowance = allowance

    def calculate_salary(self) -> float:
        return self.base_salary + self.allowance


class SalesEmployee(Employee):
    def __init__(self, employee_id: str, name: str, base_salary: float, sales_volume: float, commission_rate: float):
        super().__init__(employee_id, name, base_salary)
        self.sales_volume = sales_volume       
        self.commission_rate = commission_rate    

    def calculate_salary(self) -> float:
        return self.base_salary + (self.sales_volume * self.commission_rate)


class HourlyEmployee(Employee):
    def __init__(self, employee_id: str, name: str, hours_worked: int, hourly_rate: float):
        super().__init__(employee_id, name, base_salary=0)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self) -> float:
        return self.hours_worked * self.hourly_rate

if __name__ == "__main__":
    employee_list = [
        OfficeEmployee(employee_id="NV001", name="Nguyễn Văn A", base_salary=10000000, allowance=2000000),
        SalesEmployee(employee_id="NV002", name="Trần Thị B", base_salary=6000000, sales_volume=50000000, commission_rate=0.05),
        HourlyEmployee(employee_id="NV003", name="Lê Văn C", hours_worked=120, hourly_rate=50000)
    ]

    print("--- DANH SÁCH TÍNH LƯƠNG NHÂN VIÊN ---")

    for emp in employee_list:
        emp.display_info()