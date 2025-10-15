class Person:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
    def fullname(self):
        return f'{self.firstname} {self.lastname}'

class Employee(Person):
    def __init__(self, firstname, lastname, salary):
        super().__init__(firstname, lastname)
        self.salary = salary

    def title(self):
        return f'{self.fullname()} ({self.salary})'

class Manager(Employee):
    def __init__(self, firstname, lastname, salary, employees):
        for e in employees:
            assert isinstance(e, Employee)

        super().__init__(firstname, lastname, salary)
        self.employees = employees
    def title(self):
        return f'{self.fullname()} ({self.salary}) ({len(self.employees)} employees)'
    def add_employee(self, employee: Employee):
        assert isinstance(employee, Employee)
        self.employees.append(employee)

johanna = Person('Johanna', 'Faschingbauer')
joerg = Employee('Joerg', 'Faschingbauer', 4000)
caro = Employee('Caro', 'Faschingbauer', 5000)
isi = Manager('Isi', 'Zeilinger', 10000, [joerg])

isi.add_employee(caro)

print(joerg.fullname())
print(joerg.title())
print(isi.title())

print(issubclass(Manager, Manager))
