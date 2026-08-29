from model.person import Person
class Teacher(Person):
    def __init__(self, id, name, age, salary): 
        super().__init__(id, name, age)
        self.__subject = []
        self.__salary = salary

    def get_course(self):
        return self.__subject
    def set_course(self, subject):
        self.__subject.append(subject)

    def get_salary(self):
         return self.__salary
    def set_salary(self, salary):
        self.__salary = salary

    def display_teacher(self):
        print("ID: ", self._id )
        print("NAME: ", self._name)
        print("AGE: ", self._age)
        print("SALARY: ", self.__salary)
        print("COURSE: ", end='')
        if len(self.__subject) == 0:
            print("Not Assigned")
            return 0
        for i in self.__subject:
            print(i.get_name(),end=',')

    def showTeacherSalary(self):
        print("Teacher slaary")
        print("This is teacher Age Fast")
