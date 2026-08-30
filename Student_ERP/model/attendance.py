class Attendance:
    def __init__(self):
        self.__present = 0
        self.__absent = 0
    def mark_present(self):
        self.__present += 1 
    def mark_absent(self):
        self.__absent += 1
    def attendance_percentage(self):
        total = self.__present + self.__absent
        percent = (self.__present / total) * 100  
        return percent
    
    def display_details(self):
        print("Total Present: ", self.__present)
        print("Total Absent: ", self.__absent)
        print("Total working days: ", self.__present + self.__absent)
        p = self.attendance_percentage()
        print("Total Percentage: ", p,"%")
         
    