from model.student import Student
from model.result import Result
class ResultService:
    def add_marks(self, student, sub , marks):
        student.get_result().add_marks(subject=sub, marks=marks)

    def show_details(self, student):
        student.get_result().display_detail()