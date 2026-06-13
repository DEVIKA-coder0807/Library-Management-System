class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.__available = True

    def is_available(self):
        return self.__available

    def set_available(self, status):
        self.__available = status

    def display(self):
        status = "Available" if self.__available else "Not Available"
        print(f"{self.book_id} - {self.title} - {status}")


class Member:
    def __init__(self, member_id, member_name):
        self.member_id = member_id
        self.member_name = member_name
        self.borrowed_count = 0

    def borrow_book(self, book):
        print("Generic borrow — use a specific member type.")

    def display(self):
        print(f"ID   : {self.member_id}")
        print(f"Name : {self.member_name}")


class StudentMember(Member):
    BORROW_LIMIT = 2

    def borrow_book(self, book):
        print("Borrowing Book:")

        if self.borrowed_count >= self.BORROW_LIMIT:
            print("Borrowing limit reached.")
            return

        if not book.is_available():
            print(f"'{book.title}' is not available.")
            return

        book.set_available(False)
        self.borrowed_count += 1
        print(f"{book.title} borrowed successfully.")

    def display(self):
        super().display()
        print("Type : Student Member")
        print(f"Borrowed Books Count : {self.borrowed_count}")


class FacultyMember(Member):
    BORROW_LIMIT = 5

    def borrow_book(self, book):
        print("Borrowing Book:")

        if self.borrowed_count >= self.BORROW_LIMIT:
            print("Borrowing limit reached.")
            return

        if not book.is_available():
            print(f"'{book.title}' is not available.")
            return

        book.set_available(False)
        self.borrowed_count += 1
        print(f"{book.title} borrowed successfully.")

    def display(self):
        super().display()
        print("Type : Faculty Member")
        print(f"Borrowed Books Count : {self.borrowed_count}")


def display_all_books(books):
    for book in books:
        book.display()


def main():
    print("=" * 30)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("=" * 30)

    book1 = Book(101, "Python Programming", "John Smith")
    book2 = Book(102, "Data Structures", "Alice Brown")
    book3 = Book(103, "Database Systems", "Robert King")

    books = [book1, book2, book3]

    student = StudentMember(1, "Rahul Sharma")
    faculty = FacultyMember(2, "Dr. Mehta")

    print("\nAvailable Books")
    display_all_books(books)

    print("\nStudent Details")
    student.display()

    print()
    student.borrow_book(book1)

    print()
    student.borrow_book(book2)

    print()
    student.borrow_book(book3)

    print("\nBooks After Student Borrowing")
    display_all_books(books)

    print("\nFaculty Details")
    faculty.display()

    print()
    faculty.borrow_book(book3)

    print()
    faculty.borrow_book(book1)

    print("\nFinal Book Status")
    display_all_books(books)


if __name__ == "__main__":
    main()