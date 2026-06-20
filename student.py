from book import Person

class Student(Person):
    def __init__(self, id, name, class_name):
        super().__init__(id, name) 
        self.__class_name = class_name
        self.__borrowed_books = []   
 
    @property
    def class_name(self):
        return self.__class_name
    @property
    def borrowed_books(self):
        return self.__borrowed_books
    def borrow(self, book_id):
        self.__borrowed_books.append(book_id)
    def return_book(self, book_id):
        if book_id in self.__borrowed_books:
            self.__borrowed_books.remove(book_id)
    def show_info(self):
        borrowed = ", ".join(self.__borrowed_books) if self.__borrowed_books else "Không có"
        return f"{self.id} | {self.name} | {self.__class_name} | Sách đang mượn: {borrowed}"
    def __str__(self):
        return self.show_info()
