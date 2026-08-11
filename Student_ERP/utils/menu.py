from services.student_service import StudentService
from services.teacher_service import TeacherService
from services.course_service import CourseService
from model.student import Student
class Menu:
    def __init__(self):
        self.student = StudentService()
        self.teacher = TeacherService()
        self.course = CourseService()
        
    def main_menu(self):
        print("STUDENT ERP".center(122, "="))
        print("1. STUDENT MANAGEMENT")
        print("2. TEACHER MANAGEMENT")
        print("3. COURSE MANAGEMENT")
        print("4. FEE MANAGEMENT")
        print("5. ATTENDENCE")
        print("6. RESULTS")
        print("7. REPORTS")

        choice = int(input("Enter you choice.."))
        match choice:
            case 1:
                self.student_management()            
            case 2:
                self.teacher_management()
            case 3:
                self.course_management()
            case 4:
                self.fee_management()
            case 5:
                self.attendence()
            case 6:
                self.results()
            case 7:
                self.reports()

    def student_management(self):
        print("1. ADD STUDENT")
        print("2. UPDATE STUDENT")
        print("3. DELETE STUDENT")
        print("4. SEARCH STUDENT")
        option = int(input("Enter you choice.."))
        match option:
            case 1:
                id = int(input("Enter ID: "))
                name = input("Enter Name:")
                age = int(input("Enter age: "))
                s = Student(id, name, age)
                self.student.add_student(s)
        
            case 2:
                pass
            case 3:
                id = int(input("Enter ID: "))
                
                
            case 4:
                id = int(input("Enter ID: "))
    def teacher_management(self):
        print("1. ADD TEACHER")
        print("2. ASSIGN COURSE")
        option = int(input("Enter you choice.."))
        match option:
            case 1:
                pass
            case 2:
                pass
    def course_management(self):
        print("1. ADD COURSE")
        print("2. ENROLL STUDENT")

    def fee_management(self):
        print("1. PAY FEES")
        print("2. DUE FEES")
        print("3. FEE REPORT")

    def attendence(self):
        print("1. MARK ATTENDENCE")
        print("2. ATTENDENCE REPORT")

    def results(self):
        print("1. ADD MARKS")
        print("2. CALCULATE PERCENTAGE")
        print("3. GRADE ")

    def reports(self):
        print("1. TOTAL STUDENTS")
        print("2. AVERAGE ATTENDENCE")
        print("3. TOPPER")
        print("4. FEE PENDING")
        

        






