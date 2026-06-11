class Employee:
    def __init__(self):
     self.__salary = 50000

    def increment(self):
        self.__salary += 10000
        print("Salary increased to", self.__salary)

    def deduct(self):
        self.__salary -= 5000
        print("Salary decreased to", self.__salary)

    def get_salary(self):
        print("Current Salary =", self.__salary)


# Creating Objects
emp1 = Employee()
emp2 = Employee()

print("Employee 1:")
emp1.get_salary()
emp1.increment()
emp1.get_salary()
emp1.deduct()
emp1.get_salary()

print("\nEmployee 2:")
emp2.get_salary()
emp2.increment()
emp2.get_salary()
emp2.deduct()
emp2.get_salary()