
class Course:
    def __init__(self, c_id, name, duration,fees):
        self.__id = c_id
        self.__name = name
        self.__duration = duration
        self.__fees = fees

    def get_id(self):
        return self.__id
    def set_id(self, c_id):
        self.__id = c_id

    def get_name(self):
        return self.__name
    def set_name(self, name):
            self.__name = name

    def get_duration(self):
        return self.__duration
    def get_duration(self, duration):
        self.__duration = duration

    def get_fees(self):
        return self.__fees

    def display_details(self):
        print()
        print("COURSE_ID: ", self.__id)
        print("COURSE_NAME: ", self.__name)
        print("COURSE_DURATION: ", self.__duration)
        print("COURSE FEES: ",self.__fees)
        print()
         
    
         

         
        