class DataBase:
    __student = []
    __teacher = []
    __courses =[]

    @classmethod
    def get_student(cls):
        return cls.__student.copy()
    @classmethod
    def get_teacher(cls):
        return cls.__teacher.copy()
    @classmethod
    def get_course(cls):
        return cls.__courses.copy()
    

    

    @classmethod
    def add_student(cls, student):
        cls.__student.append(student)
    @classmethod
    def delete_student(cls, student):
        cls.__student.remove(student)
    @classmethod
    def update_student(cls, new_student, old_student):
        try:
            cls.__student.remove(old_student)
            l = len(cls.__student)
            cls.__student.insert(l-1, new_student)
        except:
            print('Can\'t Perform Operations')

    @classmethod
    def add_teacher(cls, teacher):
        cls.__teacher.append(teacher)
    @classmethod
    def delete_teacher(cls, teacher):
        cls.__teacher.remove(teacher)

    @classmethod
    def add_courses(cls, course):
        cls.__courses.append(course)
    @classmethod
    def delete_courses(cls, course):
        cls.__courses.remove(course)
