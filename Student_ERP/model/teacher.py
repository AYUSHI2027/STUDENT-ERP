from model.cost import Cost
from model.person import Person
from data.database import DataBase 
class Teacher(Person):
    def __init__(self, id, name, age,salary=None): 
        super().__init__(id, name, age)
        self.__subject = []
        self.__salary = None

    def get_course(self):
        return self.__subject.copy()
    def set_course(self, subject):
        if subject in self.__subject:
            return
        self.__subject.append(subject)
        self.calculate_salary()

    def get_salary(self):
         return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    
    def calculate_salary(self):
        if not self.__subject:
            self.__subject = 0.0
            return
        
        total_students = []

        for s in DataBase.get_student():
            student_course = s.get_course()
            if any(course in self.__subject for course in student_course):
                total_students.append(student_course.get_id())
        # if len(total_students) != 0:
        #     self.__salary = float(len(total_students)*curr_salary)
        print("total student list --- ",total_students )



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

    
