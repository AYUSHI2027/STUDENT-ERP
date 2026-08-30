from services.student_service import StudentService
from services.teacher_service import TeacherService
from services.course_service import CourseService
from services.cost_service import CostService
from services.attendance_service import AttendanceService
from services.notification_service import NotificationService
from services.result_service import ResultService

from model.student import Student
from model.teacher import Teacher
from model.course import Course
from model.notification import EmailNotification, Notification, SMSNotification, WhatsAppNotification


class Menu:
    def __init__(self):
        self.student = StudentService()
        self.teacher = TeacherService()
        self.course = CourseService()
        self.fees = CostService()
        self.attendance_service = AttendanceService()
        self.notification_service = NotificationService()
        self.result = ResultService()
        
    def main_menu(self):
        while True:
            print("STUDENT ERP".center(122, "="))
            print("1. STUDENT MANAGEMENT")
            print("2. TEACHER MANAGEMENT")
            print("3. COURSE MANAGEMENT")
            print("4. FEE MANAGEMENT")
            print("5. ATTENDANCE")
            print("6. RESULTS")
            print("7. NOTIFICATIONS")

            choice = int(input("Enter you choice: "))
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
                    self.attendance()
                case 6:
                    self.results()
                case 7:
                    self.notification()

    def student_management(self):
        print("1. ADD STUDENT")
        print("2. UPDATE STUDENT")
        print("3. REMOVE STUDENT")
        print("4. SEARCH STUDENT")
        print("5. DISPLAY STUDENT")
        print("6. ASSIGN COURSE")
        option = int(input("Enter you choice: "))
        match option:
            case 1:
                print("------ ADD STUDENT ------")
                stud_id = int(input("Enter Studend ID: "))
                student = self.student.search_student(stud_id)
                if student is None:
                    name = input("Enter NAME:")
                    age = int(input("Enter AGE: "))
                    standard = input("Enter STANDARD: ")
                    s = Student(stud_id, name, age, standard)
                    self.student.add_student(s)
                    print("Student Added succesfully! ")
                    
        
            case 2:
                print("------ UPDATE STUDENT ------")
                stud_id = int(input("Enter Studend ID: "))
                student = self.student.search_student(stud_id)
                if student is None:
                    print("Student Not Found! ")
                    return
                change = input("What needs to be updated (name/ age/ standard): ")
                name = ""
                age = 0
                standard = 0
                try:
                    if change == "name" or change == "n":
                        name = input("Enter new name: ")
                        student.set_name(name)
                    elif change == "age" or change == "a":
                        age = int(input("Enter new age: "))
                        student.set_age(age)
                    elif change == "standard" or change == "s":
                        standard = int(input("Enter new Standard: "))
                        student.set_standard(standard)

                except Exception:
                    print("INVALID CHOICE")
                
                
                self.student.update_student(stud_id, student)
                print("Student Updated Successfully! ")
                


            case 3:
                print("------ REMOVE STUDENT ------")
                stud_id = int(input("Enter Studend ID: "))
                student = self.student.search_student(stud_id)
                if student is None:
                    print("Student Not Found! ")
                    return
                
                self.student.remove_student(id)
                print("STUDENT REMOVED SUCCESSFULLY")
                
                
            case 4:
                print("------ SEARCH STUDENT ------")
                stud_id = int(input("Enter Studend ID: "))
                student = self.student.search_student(stud_id)
                if student is None:
                    print("Student Not Found! ")
                    return
                a = self.student.search_student(id)
                a.display_Student()
                

            case 5:
                #print("------ DISPLAY STUDENT ------")
                self.student.display_student()
            case 6:
                print("------ ASSIGN COURSE ------")
                stud_id = int(input("Enter Studend ID: "))
                student = self.student.search_student(stud_id)
                if student is None:
                    print("Student Not Found! ")
                    return
                course_id = int(input("Enter Course ID: "))
                student = self.student.search_student(stud_id)
                course = self.course.search_course(course_id)

                self.student.assign_course(student,course)
                
                
    def teacher_management(self):
        print("1. ADD TEACHER")
        print("2. DISPLAY TEACHER DETAILS")
        print("3. ASSIGN COURSE")
        print("4. REMOVE TEACHER")

        option = int(input("Enter you choice.."))
        match option:
            case 1:
                print("------ ADD TEACHER ------")
                tec_id = int(input("Enter Teacher ID: "))
                teacher = self.teacher.search_teacher(tec_id)
                if teacher is None:
                    name = input("Enter Name:")
                    age = int(input("Enter Age: "))
                    t = Teacher(tec_id, name, age)
                    self.teacher.add_teacher(t)
                else:
                    print("Teacher ID Already Exists!!")

            case 2:
                print("------ DISPLAY TEACHER DETAILS ------")
                self.teacher.display_teacher()

            case 3:
                print("------ ASSIGN COURSE ------")
                tec_id = int(input("Enter Teacher Id: "))
                teacher = self.teacher.search_teacher(tec_id)
                if teacher is None:
                    print("Teacher Not Found! ")
                    return
                course_id = int(input("Enter Course ID: "))
                teacher = self.teacher.search_teacher(tec_id)
                course = self.course.search_course(course_id)
                self.teacher.assign_course(teacher,course)
                
            case 4:
                print("------ REMOVE TEACHER ------")
                tec_id = int(input("Enter TEACHER ID: "))
                teacher = self.teacher.search_teacher(tec_id)
                if teacher is None:
                    print("Teacher Not Found! ")
                    return
                self.teacher.remove_teacher(id)

    def course_management(self):
        print("1. ADD COURSE")
        print("2. REMOVE COURSE")
        print("3. DISPLAY COURSE")
        print("4. SEARCH COURSE")
        
        option = int(input("Enter you choice.."))
        match option:
            case 1:
                print("------ ADD COURSE ------")
                c_id = int(input("Enter Course ID: "))
                subject = self.course.search_course(c_id)
                if subject is None:
                    sub_name = input("Enter Subject Name: ")
                    duration = input("Enter Duration in months: ")
                    fees = float(input("Enter Fees: "))
                    c = Course(c_id, sub_name, duration,fees)
                    self.course.add_courses(c)
                else:
                    print("Course ID Already Exists!! ")
            case 2: 
                print("------ REMOVE COURSE ------")
                c_id = int(input("Enter Course ID: "))
                subject = self.course.search_course(c_id)
                if subject is None:
                    print("Course Not Found!! ")
                    return
                self.course.remove_course(c_id)
                
            case 3:
                # print("------ DISPLAY COURSE ------")
                self.course.display_courses()
                
            case 4:
                print("------ SEARCH COURSE ------")
                c_id = int(input("Enter ID: "))
                subject = self.course.search_course(c_id)
                if subject is None:
                    print("Course Not Found!! ")
                    return
                a = self.course.search_course(c_id)
                a.display_details()
            
    def fee_management(self):
        stud_id = int(input("Enter Studend ID: "))
        student = self.student.search_student(stud_id)
        if student is None:
            print("Student Not Found! ")
            return
        

        print("1. PAY FEES")
        print("2. FEE REPORT")
        option = int(input("Enter you choice.."))
        match option:
            case 1:
                print("------ PAY FEES ------")
                amount = float(input("Enter Amount: "))
                self.fees.pay_fees(student, amount)
            case 2:
                self.fees.show_details(student)

    def attendance(self):
        stud_id = int(input("Enter Studend ID: "))
        student = self.student.search_student(stud_id)
        if student is None:
            print("Student Not Found! ")
            return
        print("1. MARK ATTENDANCE")
        print("2. ATTENDANCE REPORT")
        option = int(input("Enter you choice.."))
        match option:
            case 1:
                attend = input("Enter a/p for Abesnt or Present")
                if attend == "a":
                    self.attendance_service.mark_absent(student)
                elif attend == "p":
                    self.attendance_service.mark_present(student)
                else:
                    print("Invalid")

            case 2:
                self.attendance_service.show_attendance(student)
                
    def results(self):
        stud_id = int(input("Enter Student ID: "))
        student = self.student.search_student(stud_id)
        if student is None:
            print("Student Not Found! ")
            return
        print("1. ADD MARKS")
        print("2. SHOW RESULT")
        option = int(input("Enter you choice: "))
        match option:
            case 1:
                try:
                    c_id = int(input("Enter Course ID: "))
                except Exception as e:
                    print(e)
                subject = self.course.search_course(c_id)
                if subject is None:
                    print("Course Not Found!! ")
                    return
                marks_scored = int(input("Enter Scored Marks"))
                self.result.add_marks(student = student, sub=subject.get_name() ,marks=marks_scored)

            case 2:
                # print("Calculate Percentage")
                self.result.show_details(student)    

    def notification(self):
        sender = int(input("Enter Sender's ID"))
        teacher = self.teacher.search_teacher(sender)
        student = self.student.search_student(sender)
        sender_name = ""
        receiver_name = ""
        if student is None and teacher is None:
            print("Sender Not Found! ")
            return
        elif student is not None:
            sender_name = student.get_name()
            print("Sender's Name: ", sender_name)
        elif teacher is not None:
            print("Sender's Name: ", sender_name)
        else:
            print("Sender Not Found! ")

        receiver = int(input("Enter Receiver's ID"))
        teacher = self.teacher.search_teacher(receiver)
        student = self.student.search_student(receiver)
        if student is None and teacher is None:
            print("Receiver Not Found! ")
            return
        elif student is not None:
            receiver_name = student.get_name()
            print("Receiver's Name: ", receiver_name)
        elif teacher is not None:
            print("Receiver's Name: ", receiver_name)
        else:
            print("Receiver Not Found! ")

        message = input("Enter Message: ")
        print("==== MESSAGE TYPE ====")
        print("1. Email")
        print("2. WhatsApp")
        print("3. SMS")
        choice = int(input("Enter Choice: "))     
        notification = None   
        match choice:
            case 1:
                #print("Email")
                notification = EmailNotification()
            case 2:
                #print("WhatsApp")
                notification = WhatsAppNotification()
            case 3:
                #print("SMS")
                notification = SMSNotification()
            case _:
                print("Invalid Choice")
                return
        self.notification_service.send_message(
            notification, message
        )
        print("From: ", sender_name)
        print("To: ", receiver_name)



        

        

                    
        
        

        



        
        
        

        






