
# from model.student import Student
class FeesService:
    def pay_fees(self, student, amount):
        if student.get_fee() is None:
            print("Course Not Assigned")
            return
        student.get_fee().pay_fees(amount)

    def show_details(self, student):
        student.get_fee().display_details()

        