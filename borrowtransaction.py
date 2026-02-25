class BorrowTransaction:
    def __init__(self, book ,member, staff, borrow_date):
        self.book = book
        self.member = member
        self.staff = staff
        self.borrow_date = borrow_date
        self.returned = False

    def borrow_book(self):
        if not self.book.is_borrowed:
            self.book.is_borrowed = True or False
            self.member.borrowed_books.append(self)
            print(f"{self.member.nama} meminjam buku {self.book.title} oleh {self.staff.nama}")
        else:
            print("Maaf, buku", self.book.title, "sedang dipinjam.")
    
    def return_book(self):
        if not self.returned:
            self.book.return_book()
            self.returned = True
            print(f"{self.member.nama} mengembalikan buku {self.book.title} oleh {self.staff.nama}")