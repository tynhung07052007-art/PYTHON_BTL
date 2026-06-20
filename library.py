from book import Book
from student import Student

class BookNotFoundError(Exception):
    pass
class StudentNotFoundError(Exception):
    pass
 
class Library:
    def __init__(self):
        self.books = {}      
        self.students = {}   

    def add_book(self, id, title, author, quantity):
        if id in self.books:
            raise ValueError(f"Mã sách '{id}' đã tồn tại!")
        book = Book(id, title, author, quantity)
        self.books[id] = book
        return book
 
    def view_books(self):
        if not self.books:
            print("Thư viện hiện chưa có sách nào.")
            return
        print("-" * 55)
        for book in self.books.values():
            print(book.show_info())
        print("-" * 55)
 
    def search_book(self, id):
        book = self.books.get(id)
        if book is None:
            raise BookNotFoundError("Book not found")
        return book
 
    def delete_book(self, id):
        if id not in self.books:
            raise BookNotFoundError("Book not found")
        del self.books[id]
 
    def add_student(self, id, name, class_name):
        if id in self.students:
            raise ValueError(f"Mã sinh viên '{id}' đã tồn tại!")
        student = Student(id, name, class_name)
        self.students[id] = student
        return student
 
    def view_students(self):
        if not self.students:
            print("Chưa có sinh viên nào trong hệ thống.")
            return
        print("-" * 60)
        for student in self.students.values():
            print(student.show_info())
        print("-" * 60)
 
    def search_student(self, id):
        student = self.students.get(id)
        if student is None:
            raise StudentNotFoundError("Student not found")
        return student
 
    def delete_student(self, id):
        if id not in self.students:
            raise StudentNotFoundError("Student not found")
        del self.students[id]

    def borrow_book(self, student_id, book_id):
        student = self.search_student(student_id)   
        book = self.search_book(book_id)             
        if book.quantity <= 0:
            raise ValueError(f"Sách '{book.title}' đã hết, không thể mượn!")
        book.decrease_quantity()
        student.borrow(book_id)
        return book, student
 
    def return_book(self, student_id, book_id):
        student = self.search_student(student_id)
        book = self.search_book(book_id)
        if book_id not in student.borrowed_books:
            raise ValueError(f"Sinh viên '{student.name}' không mượn sách '{book_id}' này!")
        book.increase_quantity()
        student.return_book(book_id)
        return book, student
 