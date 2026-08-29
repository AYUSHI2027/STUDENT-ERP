class Result:
    def __init__(self):
        self.__subject = dict()

    def add_marks(self, marks, subject):
        self.__subject[subject] = marks

    def percentage(self):
        total = sum(self.__subject.values())
        length = len(self.__subject)
        percent = (total/length) * 100
        return percent

    def grade(self):
        percent = self.percentage()
        if percent >= 90:
            return "Grade A"
        elif percent >= 75 and percent <90:
            return "Grade B"
        elif percent >= 60 and percent <75:
            return "Grade C"
        elif percent >= 45 and percent <60:
                    return "Grade D"
        else:
            return "Fail"

        
    def display_detail(self):
        for a,b in self.__subject.items():
            print("Subject: ", a, "Marks: ", b)

        total = sum(self.__subject.values())
        length = len(self.__subject)
        

        p = self.percentage
        g = self.grade

        print("Maximum Marks: ", len * 100)
        print("Marks Obtained: ", total)
        print("Percentage: ", p)
        print("Grade: ", g)
            
            
        
        





