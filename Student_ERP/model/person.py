from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, id, name, age):
        self.__id = id
        self.__name = name
        self.__age = age


    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name
    def set_name(self, name):
        self.__name = name

    def get_age(self):
        return self.__age
    def set_age(self,age):
        self.__age = age

    

