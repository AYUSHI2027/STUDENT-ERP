from model.student import Attendance 
class AttendanceService:
    def mark_present(self, student):
        student.get_attendance().mark_present()

    def mark_absent(self, student):
        student.get_attendance().mark_absent()

    def show_attendance(self, student):
        student.get_attendance().display_details()
        