# main.py

from models import Book, DVD, LibraryItem, Magazine, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 42)
dvd = DVD("AI Explained", 3, 95)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling (already borrowed)
print("=== Borrowing ===")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow-limit error and not-borrowed error
print("\n=== Borrow Limit & Return Errors ===")
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: limit reached (max_items=1)
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.return_item(dvd)  # should fail: not borrowed by Bob
except ValueError as e:
    print("Could not return:", e)

print("Alice's borrowed titles:", alice.borrowed_titles())
print("Bob's borrowed titles:", bob.borrowed_titles())

# Returning a borrowed item with late days
fee = alice.return_item(book, days_late=3)
print(f"Alice returned '{book.title}' 3 days late. Late fee: Rs {fee}")
print("Alice's borrowed titles after return:", alice.borrowed_titles())

# 3. Polymorphism: one loop, no type checks
print("\n=== Polymorphic Late Fees (3 days late) ===")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Class attribute shared by all objects
print("\n=== Class Attribute ===")
print("Total items created:", Book.total_items)
print("Total items via parent:", LibraryItem.total_items)

# 5. Encapsulation and Abstraction checks
print("\n=== Encapsulation & Abstraction ===")
try:
    print(book.__available)
except AttributeError as e:
    print("Direct access to book.__available failed:", e)
print("Availability via is_available():", book.is_available())

try:
    LibraryItem("Abstract Test", 99)
except TypeError as e:
    print("Instantiating LibraryItem directly failed:", e)
