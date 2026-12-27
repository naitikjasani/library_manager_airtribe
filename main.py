# main.py
from models import LibraryItem, Book, Magazine, DVD, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 45)
dvd = DVD("Planet Earth", 3, 90)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
print("--- 1. Borrowing ---")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow limit, returns, and returning something not borrowed
print("\n--- 2. Limits and returns ---")
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: Bob's limit is 1
except ValueError as e:
    print("Could not borrow:", e)

print("Alice has:", alice.borrowed_titles())
print("Bob has:", bob.borrowed_titles())

try:
    fee = alice.return_item(book, days_late=3)
    print("Alice returned Python 101, late fee: Rs", fee)
    alice.return_item(dvd)  # should fail: Alice never borrowed it
except ValueError as e:
    print("Could not return:", e)

print("Alice has:", alice.borrowed_titles())

# 3. Polymorphism: one loop, no type checks
print("\n--- 3. Late fees ---")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Class attribute shared by all objects
print("\n--- 4. Class attribute ---")
print("Total items created:", Book.total_items)

# 5. Encapsulation: the private attribute is not reachable by its plain name
print("\n--- 5. Encapsulation ---")
try:
    print(book.__available)
except AttributeError as e:
    print("AttributeError:", e)
print("Is Python 101 available?", book.is_available())
print("Is Tech Monthly available?", magazine.is_available())

# 6. Abstraction: the parent class cannot be created directly
print("\n--- 6. Abstraction ---")
try:
    LibraryItem("x", 1)
except TypeError as e:
    print("TypeError:", e)
