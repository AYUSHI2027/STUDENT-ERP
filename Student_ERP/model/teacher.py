from person import Person
class Teacher(Person):
    def __init__(self, id, name, age, salary, subject = 0): 
        super().__init__(id, name, age)
        self.__subject = subject
        self.__salary = salary

    def get_subject(self):
        return self.__subject
    def set_subject(self, subject):
        self.__subject = subject

    def get_salary(self):
         return self.__salary
    def set_salary(self, salary):
        self.__salary = salary

    def ShowTeacherName(self):
        print("this is a teacher")

    def showTeacherAge(self):
        print("This is teacher age")

    def showTeacherSalary(self):
        print("Teacher slaary")
        print("This is teacher Age Fast")
