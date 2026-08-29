from model.student import Student
from model.result import Result
class ResultService:
    def add_marks(self, student):
        sub = input("Enter Subject: ")
        marks = int(input("Enter Marks Obtained: "))
        student.get_result().add_marks(sub, marks)

    def show_details(self, student):
        student.get_result().display_detail()