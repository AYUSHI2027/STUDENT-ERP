from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, id, name, age):
        self._id = id
        self._name = name
        self._age = age


    def get_id(self):
        return self._id

    def get_name(self):
        return self._name
    def set_name(self, name):
        self._name = name

    def get_age(self):
        return self._age
    def set_age(self,age):
        self._age = age

    

