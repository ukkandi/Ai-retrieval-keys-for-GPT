# python oop
class Employee:
    num_of_emps = 0
    raise_amount = 1.5

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + '.' + last + "@company.com"
        self.pay = pay

        Employee.num_of_emps += 1
    
    def fullname(self):
        return '{} {}'.format(self.first, self.last)
    
    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)
    
    @classmethod
    def set_raise_amt(cls, amount):
        cls.raise_amt = amount
    
    @classmethod
    def from_string(cls):
        pass

emp_1 = Employee('Uday', 'Kandi', 100000 )
emp_2 = Employee('Another', "Person", 50000)

print(emp_1.__dict__)
#print(Employee.raise_amount)
