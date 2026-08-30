
# from model.student import Student
class CostService:
    def pay_fees(self, student, amount):
        if student.get_fee() is None:
            print("Course Not Assigned")
            return
        student.get_fee().pay_fees(amount)

    def show_details(self, student):
        fee = student.get_fee()
        if fee is not None:
            fee.display_details()
        else:
            print("Student hasn't enrolled in any course")

        