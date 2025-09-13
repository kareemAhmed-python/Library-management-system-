
class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available

    def display_info(self):
        status = "Available"if self.available else "Not Available"
        print(f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}, Status: {status}")


class Member:
    def __init__(self, name, membership_id):
        self.name = name
        self.membership_id = membership_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.available:
            self.borrowed_books.append(book)
            book.available = False
            print(f"{self.name} borrowed '{book.title}'.")
        else:
            print(f"Sorry, '{book.title}' is not available.")

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.available = True
            print(f"{self.name} returned '{book.title}'.")
        else:
            print(f"{self.name} did not borrow '{book.title}'.")


class StaffMember(Member):
    def __init__(self, name, membership_id, staff_id):
        super().__init__(name, membership_id)
        self.staff_id = staff_id

    def add_book(self, library, book):
        library.books.append(book)
        print(f"Staff {self.name} added '{book.title}' to the library.")

class Library:
    def __init__(self):
        self.books = []

    def display_books(self):
        print("\nLibrary Books:")
        for book in self.books:
            book.display_info()
        print()

if __name__ == "__main__":
    
    library = Library()
    
    book1 = Book("1984", "Egyption history", "12345")
    book2 = Book("priymads", "Harper Lee", "67890")

    staff = StaffMember("Alice", "M001", "S001")
    staff.add_book(library, book1)
    staff.add_book(library, book2)
   
    library.display_books()
   
    member = Member("Bob", "M002")
    member.borrow_book(book1)
    library.display_books()

    member.return_book(book1)
    library.display_books()
