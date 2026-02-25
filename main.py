from book import Book
from member import Member
from staff import Staff
from borrowtransaction import BorrowTransaction


def main():
    # Membuat objek
    book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565")
    book2 = Book("To Kill a Mockingbird", "Harper Lee", "978-0061120084")

    member1 = Member("Alice", "M001")
    staff1 = Staff("Bob", "S001")

    # Transaksi peminjaman
    transaction1 = BorrowTransaction(book1, member1, staff1, "2024-06-01")
    transaction1.borrow_book()

    # Mengembalikan buku
    transaction1.return_book()

    print("\n--- Status Buku ---")
    print(f"{book1.title} - Dipinjam: {book1.is_borrowed}")
    print(f"{book2.title} - Dipinjam: {book2.is_borrowed}")


if __name__ == "__main__":
    main()