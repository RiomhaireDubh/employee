from abc import ABC, abstractmethod

class Employee(ABC):
    employee_count = 0

    def __init__(self, fname, lname):
        if not fname:
            raise ValueError("First name must not be empty.")
        if not lname:
            raise ValueError("Last name must not be empty.")

        self.firstname = fname
        self.lastname = lname
        self._paycheck = 0

        Employee.employee_count += 1

    @property
    def paycheck(self):
        return self._paycheck

    @paycheck.setter
    def paycheck(self, amount):
        if amount >= 0:
            self._paycheck = amount
        else:
            print("Pay must be non-negative. Using 0. Please adjust.")
            self._paycheck = 0

    def __str__(self):
        return f"{self.firstname} {self.lastname} earned ${self._paycheck:.0f}"

    @abstractmethod
    def calculate_pay(self):
        pass

    @classmethod
    def get_employee_count(cls):
        return cls.employee_count


class Hourly(Employee):
    def __init__(self, fn, ln):
        super().__init__(fn, ln)
        self._hours = 0
        self._rate = 0

    @property
    def hours(self):
        return self._hours

    @hours.setter
    def hours(self, hrs):
        if hrs >= 0:
            self._hours = hrs
        else:
            print("Hours must be non-negative. Using 0. Please adjust.")
            self._hours = 0

    @property
    def rate(self):
        return self._rate

    @rate.setter
    def rate(self, r):
        if r >= 0:
            self._rate = r
        else:
            print("Pay rate must be non-negative. Using 0. Please adjust.")
            self._rate = 0

    def calculate_pay(self):
        self.paycheck = self.hours * self.rate
        return self.paycheck
