class Enrollment:
    def __init__(self, name, dob):
        self.name = name
        self.dob = dob

    def display(self):
        print(f'Name: {self.name}, DOB: {self.dob}')

    
obj1 = Enrollment("Hey Ram", "01-01-2000")
obj2 = Enrollment("Hello Krishna", "02-02-2002")

obj1.display()
obj2.display()
