from model.person import Person
from model.attendance import Attendance
from model.result import Result
from model.cost import Cost
class Student(Person):
    def __init__(self, id, name, age, standard): 
        super().__init__(id, name, age)
        self.__standard = standard
        self.__course = []
        self.__fees = None
        self.__attendance = Attendance()
        self.__result = Result()
        
    def get_standard(self):
        return self.__standard
    def set_standard(self, standard):
        self.__standard = standard

    def get_course(self):
        return self.__course.copy()
    
    def set_course(self, course):
        if course in self.__course:
            return
        self.__course.append(course)

        if self.__fees is None:
            self.__fees = Cost(course.get_fees())
        else:
            self.__fees.add_fees(course.get_fees())

    def get_fee(self):
        return self.__fees

    def get_total_fees(self):
        total = 0
        for i in self.__course:
            total += i.get_fee()
        return total

    def get_result(self):
        return self.__result
    def get_attendance(self):
        return self.__attendance
    

    def display_Student(self):
        print("\n ------ DISPLAY STUDENT DETAILS ------")
        print("ID: ", self._id )
        print("NAME: ", self._name)
        print("AGE: ", self._age)
        print("CLASS: ", self.__standard)
        print("COURSE: ",end='')
        if len(self.__course) == 0:
            print("Not Assigned")
            return 0
        for i in self.__course:
            print(i.get_name(),end=',')
        print()
