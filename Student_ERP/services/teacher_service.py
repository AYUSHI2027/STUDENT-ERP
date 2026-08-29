from data.database import DataBase 
class TeacherService:
    def add_teacher(self, teacher):
        DataBase.add_teacher(teacher)
        

    def remove_teacher(self, id):
       teach = self.search_teacher(id) 
       if teach is not None:
           DataBase.delete_teacher(teach)
       
    def display_teacher(self):
        for teacher in DataBase.get_teacher():
            teacher.display_teacher()

        
    def search_teacher(self, teacher_id):
        for teacher in DataBase.get_teacher():
            if teacher_id == teacher.get_id():
                return teacher
        return None

    def assign_course(self, teacher, course):
        teacher.set_course(course)
        print("Course Assigned Successfully!")



