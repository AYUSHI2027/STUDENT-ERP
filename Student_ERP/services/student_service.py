from data.database import DataBase 
class StudentService:
    def add_student(self, student):
        DataBase.add_student(student)
        

    def remove_student(self, id):
       stud = self.search_student(id) 
       if stud is not None:
           DataBase.delete_student(stud)
       
    def display_student(self):
        for student in DataBase.get_student():
            student.display_Student()

        
    def search_student(self, student_id):
        for student in DataBase.get_student():
            if student_id == student.get_id():
                return student
        return None

    def update_student(self, student_id, new_student):
        old_student = self.search_student(student_id)
        DataBase.update_student(new_student, old_student)

    def assign_course(self, student, course):
        student.set_course(course)
        for teacher in DataBase.get_teacher():
            if course in teacher.get_course():
                teacher.calculate_salary()
        print("Course Assigned Successfully!")

        
        


       
        




