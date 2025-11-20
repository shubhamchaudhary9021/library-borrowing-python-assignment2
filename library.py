# ---------------------------------------------
# Name: shubham chaudhary
# Date: 20/11/2025
# Project: Library Inventory & Borrowing System
# ---------------------------------------------

books = {}        # Stores book details
borrowed = {}     # Stores borrowed info (student -> bookID)


# -----------------------
# Add Book
# -----------------------
def add_book():
    print("\n--- Add Book ---")
    book_id = input("Enter Book ID: ").upper()
    title = input("Enter Title: ")
    author = input("Enter Author Name: ")
    copies = int(input("Enter Number of Copies: "))

    books[book_id] = {"title": title, "author": author, "copies": copies}
    print("Book Added Successfully!")


# -----------------------
# View Books
# -----------------------
def view_books():
    print("\n--- Book List ---")
    print("ID\tTitle\tAuthor\tCopies")
    print("--------------------------------------------")

    for bid, info in books.items():
        print(f"{bid}\t{info['title']}\t{info['author']}\t{info['copies']}")


# -----------------------
# Search Book
# -----------------------
def search_book():
    print("\n--- Search Book ---")
    print("1. By Book ID")
    print("2. By Title")
    choice = input("Enter choice: ")

    if choice == "1":
        bid = input("Enter Book ID: ").upper()
        if bid in books:
            print("Book Found:", books[bid])
        else:
            print("Book Not Found")

    elif choice == "2":
        title = input("Enter title keyword: ").lower()
        found = False
        for bid, info in books.items():
            if title in info["title"].lower():
                print("Book Found:", bid, info)
                found = True
        if not found:
            print("Book Not Found")


# -----------------------
# Borrow Book
# -----------------------
def borrow_book():
    print("\n--- Borrow Book ---")
    student = input("Enter Student Name: ")
    book_id = input("Enter Book ID: ").upper()

    if book_id in books and books[book_id]["copies"] > 0:
        books[book_id]["copies"] -= 1
        borrowed[student] = book_id
        print("Book Borrowed Successfully!")
    else:
        print("Book Not Available!")


# -----------------------
# Return Book
# -----------------------
def return_book():
    print("\n--- Return Book ---")
    student = input("Enter Student Name: ")
    book_id = input("Enter Book ID: ").upper()

    if student in borrowed and borrowed[student] == book_id:
        books[book_id]["copies"] += 1
        del borrowed[student]
        print("Book Returned successfully!")
    else:
        print("Borrow record not found.")

    # List comprehension for all borrowed
    borrowed_list = [f"{s} -> {b}" for s, b in borrowed.items()]
    print("Borrowed List:", borrowed_list)


# -----------------------
# Main Menu Loop
# -----------------------
def main():
    while True:
        print("\n===== Library Manager =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("Exiting Program...")
            break
        else:
            print("Invalid Choice!")


# Run the program
main()