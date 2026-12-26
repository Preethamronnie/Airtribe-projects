from models import DVD, Book, LibraryItem, Magazine, Member


def main():
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Tech Monthly", 2, 12)
    dvd = DVD("Ocean Life", 3, 95)
    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    print("Borrowing and returning")
    try:
        alice.borrow(book)
        print(f"{alice.name} borrowed '{book.title}'.")
        bob.borrow(book)
    except ValueError as error:
        print("Could not borrow:", error)

    try:
        bob.borrow(magazine)
        print(f"{bob.name} borrowed '{magazine.title}'.")
        bob.borrow(dvd)
    except ValueError as error:
        print("Could not borrow:", error)

    print(f"{alice.name}'s borrowed titles: {alice.borrowed_titles()}")
    print(f"{bob.name}'s borrowed titles: {bob.borrowed_titles()}")

    try:
        bob.return_item(book)
    except ValueError as error:
        print("Could not return:", error)

    print()
    print("Late fees for 3 days")
    for item in [book, magazine, dvd]:
        print(f"{item.describe()} -> Rs {item.late_fee(3)}")
    print("Total items created:", LibraryItem.total_items)

    print()
    print("Checking availability")
    try:
        print(book.__available)
    except AttributeError:
        print("Direct access to __available raised AttributeError.")
    print(f"Book available before return: {book.is_available()}")

    try:
        fee = alice.return_item(book, days_late=3)
        print(f"{alice.name} returned '{book.title}'. Late fee: Rs {fee}.")
        fee = bob.return_item(magazine)
        print(f"{bob.name} returned '{magazine.title}'. Late fee: Rs {fee}.")
    except ValueError as error:
        print("Could not return:", error)
    print(f"Book available after return: {book.is_available()}")
    print(f"{alice.name}'s borrowed titles after return: {alice.borrowed_titles()}")


if __name__ == "__main__":
    main()
