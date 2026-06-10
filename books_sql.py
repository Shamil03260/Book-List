import sqlite3

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    year INTEGER,
    price INTEGER
)
""")


def add_book():
    name = input("Enter book name: ").capitalize()
    try:
        year = int(input("Enter book year: "))
    except ValueError:
        print("Invalid year")
        return
    try:
        price = int(input("Enter book price: "))
    except ValueError:
        print("Invalid price")
        return
    cursor.execute("INSERT INTO books VALUES (NULL, ?, ?, ?)", (name, year, price))
    conn.commit()

def show_books():
    cursor.execute("SELECT * FROM books")
    all_books = cursor.fetchall()

    if not all_books:
        print("Books list is empty")
        return

    print("---BOOKS---")
    for b in all_books:
        print(f"ID: {b[0]}")
        print(f"Name: {b[1]}")
        print(f"Year: {b[2]}")
        print(f"Price: {b[3]}"+"$")
        print("-" * 20)

def delete_book():
    cursor.execute("SELECT * FROM books")
    all_books = cursor.fetchall()
    if not all_books:
        print("Books list is empty")
        return

    choice = input("Delete by ID or Name? (id/name): ").lower()

    if choice == 'id':
        try:
            book_id = int(input("Enter ID: "))
        except ValueError:
            print("Invalid ID")
            return

        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        book = cursor.fetchone()

        if book:
            cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
            print("Deleted:", book[1])
            conn.commit()
        else:
            print("Book not found")

    elif choice == 'name':
        book_name = input("Enter book name: ").capitalize()

        cursor.execute("SELECT * FROM books WHERE name = ?", (book_name,))
        books = cursor.fetchall()

        if books:
            cursor.execute("DELETE FROM books WHERE name = ?", (book_name,))
            conn.commit()
            print(f"Deleted: {book_name}")
        else:
            print("Book not found")

    else:
        print("Invalid choice")

def update_book():
    try:
        book_id = int(input("Enter ID: "))
    except ValueError:
        print("Invalid ID")
        return
    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()
    if book:
        choice = input("Update what? (all/name/year/price): ").lower()
        if choice == "all":

            new_book_name = input("Enter new book name: ").capitalize()
            new_book_year = int(input("Enter new book year: "))
            new_book_price = int(input("Enter new book price: "))
            cursor.execute(
                "UPDATE books SET name = ?, year = ?, price = ? WHERE id = ?",
                (new_book_name, new_book_year, new_book_price, book_id)
                )
            conn.commit()
        elif choice == "name":
            new_book_name = input("Enter new book name: ").capitalize()
            cursor.execute("UPDATE books SET name = ? WHERE id = ?",(new_book_name, book_id))
            conn.commit()
        elif choice == "year":
            try:
                new_book_year = int(input("Enter new book year: "))
            except ValueError:
                print("Invalid year")
                return
            cursor.execute("UPDATE books SET year = ? WHERE id = ?",(new_book_year, book_id))
            conn.commit()
        elif choice == "price":
            try:
                new_book_price = int(input("Enter new book price: "))
            except ValueError:
                print("Invalid price")
                return
            cursor.execute("UPDATE books SET price = ? WHERE id = ?",(new_book_price, book_id))
            conn.commit()
    else:
        print("Invalid ID")
        return

def delete_all():
    sure = input("Are you sure? (y/n): ").lower()
    if sure == "y":
        cursor.execute("DELETE FROM books")
        conn.commit()
        print("All books have deleted!")
    elif sure == "n":
        print("Operation cancelled.")
    else:
        print("Invalid input. Please enter 'y' or 'n'.")

while True:
    print("---BOOK LIST---")
    print("1. Add book")
    print("2. Show books")
    print("3. Delete book")
    print("4. Delete all books")
    print("5. Update book")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == '1':
        add_book()
    elif choice == '2':
        show_books()
    elif choice == '3':
        delete_book()
    elif choice == '4':
        delete_all()
    elif choice == '5':
        update_book()
    elif choice == '6':
        print("Exiting the program...")
        break
    else:
        print("Invalid input.")

conn.close()