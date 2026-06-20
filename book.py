from abc import ABC, abstractmethod
 
class Person(ABC):
    def __init__(self, id, name):
        self._id = id
        self._name = name
    @property
    def id(self):
        return self._id
    @property
    def name(self):
        return self._name
    @abstractmethod
    def show_info(self):
        pass
 
class Book:
    def __init__(self, id, title, author, quantity):
        self.__id = id
        self.__title = title
        self.__author = author
 
        if quantity < 0:
            raise ValueError("Số lượng sách không được âm!")
        self.__quantity = quantity
    @property
    def id(self):
        return self.__id
    @property
    def title(self):
        return self.__title
    @property
    def author(self):
        return self.__author
    @property
    def quantity(self):
        return self.__quantity

    def decrease_quantity(self):
        if self.__quantity <= 0:
            raise ValueError(f"Sách '{self.__title}' đã hết, không thể mượn!")
        self.__quantity -= 1
 
    def increase_quantity(self):
        self.__quantity += 1
 
    def show_info(self):
        return f"{self.__id} | {self.__title} | {self.__author} | {self.__quantity}"
 
    def __str__(self):
        return self.show_info()