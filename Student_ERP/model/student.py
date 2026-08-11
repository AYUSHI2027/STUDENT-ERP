from person import Person
class Student(Person):
    def __init__(self, id, name, age, standard, course): 
        super().__init__(id, name, age)
        self.__standard = standard
        self.__course = course

    def get_standard(self):
        return self.__standard
    def set_standard(self, standard):
        self.__standard = standard

    def get_course(self):
         return self.__course
    def set_course(self, course):
        self.__course = course

    def display_Student(self):
        print("ID: ", self.__id )
        print("NAME: ", self.__name)
        print("AGE: ", self.__age)
        print("CLASS: ", self.__standard)
        print("COURSE: ", self.__course)
