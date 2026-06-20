
from library import Library, BookNotFoundError, StudentNotFoundError
 
 
def input_int(prompt):
    while True:
        value = input(prompt)
        try:
            return int(value)
        except ValueError:
            print(f" Lỗi: '{value}' không phải là số nguyên hợp lệ. Vui lòng nhập lại!")
 
def print_menu():
    print("\n========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Add Student")
    print("6. View Students")
    print("7. Search Student")
    print("8. Delete Student")
    print("9. Borrow Book")
    print("10. Return Book")
    print("0. Exit")
    print("==========================================")

def add_book(library):
    try:
        id = input("Mã sách: ").strip()
        title = input("Tên sách: ").strip()
        author = input("Tác giả: ").strip()
        quantity = input_int("Số lượng: ")
 
        if quantity < 0:
            print("Lỗi: Số lượng sách không được âm!")
            return
        book = library.add_book(id, title, author, quantity)
        print(f"Đã thêm sách thành công: {book.show_info()}")
    except ValueError as e:
        print(f"Lỗi: {e}")

def view_books(library):
    library.view_books()
    
def search_book(library):
    id = input("Nhập mã sách: ").strip()
    try:
        book = library.search_book(id)
        print(f"Đã tìm thấy sách: {book.show_info()}")
    except BookNotFoundError as e:
        print(f"{e}")
        
def delete_book(library):
    id = input("Nhập mã sách cần xóa: ").strip()
    try:
        library.delete_book(id)
        print(f"Đã xóa sách có mã '{id}' thành công.")
    except BookNotFoundError as e:
        print(f"{e}") 
        
def add_student(library):
    try:
        id = input("Mã sinh viên: ").strip()
        name = input("Họ tên: ").strip()
        class_name = input("Lớp: ").strip()
 
        student = library.add_student(id, name, class_name)
        print(f"Đã thêm sinh viên thành công: {student.show_info()}")
    except ValueError as e:
        print(f"Lỗi: {e}")
 
def view_students(library):
    library.view_students()

def search_student(library):
    id = input("Nhập mã sinh viên: ").strip()
    try:
        student = library.search_student(id)
        print(f"Đã tìm thấy sinh viên: {student.show_info()}")
    except StudentNotFoundError as e:
        print(f"{e}")
 
def delete_student(library):
    id = input("Nhập mã sinh viên cần xóa: ").strip()
    try:
        library.delete_student(id)
        print(f"Đã xóa sinh viên có mã '{id}' thành công.")
    except StudentNotFoundError as e:
        print(f"{e}")
 
def borrow_book(library):
    student_id = input("Nhập mã sinh viên: ").strip()
    book_id = input("Nhập mã sách muốn mượn: ").strip()
    try:
        book, student = library.borrow_book(student_id, book_id)
        print(f"Sinh viên '{student.name}' đã mượn sách '{book.title}' thành công.")
        print(f"   Số lượng sách còn lại: {book.quantity}")
    except (BookNotFoundError, StudentNotFoundError) as e:
        print(f"{e}")
    except ValueError as e:
        print(f"{e}")
 
def return_book(library):
    student_id = input("Nhập mã sinh viên: ").strip()
    book_id = input("Nhập mã sách muốn trả: ").strip()
    try:
        book, student = library.return_book(student_id, book_id)
        print(f"Sinh viên '{student.name}' đã trả sách '{book.title}' thành công.")
        print(f"   Số lượng sách hiện tại: {book.quantity}")
    except (BookNotFoundError, StudentNotFoundError) as e:
        print(f"{e}")
    except ValueError as e:
        print(f"{e}")
 
def main():
    library = Library()
    actions = {
        "1": lambda: 
            add_book(library),
        "2": lambda: 
            view_books(library),
        "3": lambda: 
            search_book(library),
        "4": lambda: 
            delete_book(library),
        "5": lambda: 
            add_student(library),
        "6": lambda: 
            view_students(library),
        "7": lambda: 
            search_student(library),
        "8": lambda: 
            delete_student(library),
        "9": lambda: 
            borrow_book(library),
        "10": lambda: 
            return_book(library),
    }
    while True:
        print_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "0":
            print("Tạm biệt! Cảm ơn bạn đã sử dụng chương trình.")
            break
        action = actions.get(choice)
        if action:
            try:
                action()
            except Exception as e:
                print(f"Đã xảy ra lỗi không mong muốn: {e}")
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại.")

if __name__ == "__main__":
    main()
 