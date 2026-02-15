class EmployeeSalary:
    hourly_payment=400 #создали переменную класса, почасовой уровень оплаты
    def __init__(self,name,hours,rest_days,email): #инициализировали атрибуты через конструктор
        self.name=name
        self.hours=hours
        self.rest_days=rest_days
        self.email=email
    @classmethod
    def get_hours(cls,name,rest_days,email): #создали метод класса с атрибутами
        hours= (7 - rest_days) * 8 #созадание отсутствующей переменной(часы) через формулу
        return cls(name, hours, rest_days, email)
        
    @classmethod
    def get_email(cls,name,hours, rest_days): #создали метод класса с атрибутами
        email=f"{name}@email.com"  #созадание отсутствующей переменной через формулу
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls,hourly_payment):
        cls.hourly_payment=hourly_payment  #замена значения локальной переменной класса на иное(изменяем почасовую оплату)
    def salary(self):
        return self.hours * self.hourly_payment  #рассчитываем зарплату сотрудника
    
emp1 = EmployeeSalary.get_hours("Иван", 2, "ivan@email.com")
print(emp1.hours)      # 40
print(emp1.salary())   # 16000

emp2 = EmployeeSalary.get_email("Анна", 32, 3)
print(emp2.email)      # Анна@email.com

         