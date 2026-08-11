from data.database import DataBase 
class CourseService:
    def add_courses(self, course):
        DataBase.add_courses(course)
        

    def remove_course(self, id):
       subject = self.search_student(id) 
       if subject is not None:
           DataBase.delete_courses(subject)
       
    def display_courses():
        for course in DataBase.get_course():
            course.display_Student()

        
    def search_course(self, course_id):
        for course in DataBase.get_student():
            if course_id == course.get_id():
                return course
        return None