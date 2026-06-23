import sys
from db_handler_module import init_db, seed_data
from library_operations_manager import (
    add_book, get_all_books, remove_book,
    add_member, get_all_members,
    borrow_book, return_book, get_all_transactions
)

def display_menu():
    print("\n--- Welcome to the Lemon Library Management Console ---")
    print("1. Add a new book to the collection")
    print("2. View all books in the collection")
    print("3. Remove a book from the collection")
    print("4. Register a new member")
    print("5. View all registered members")
    print("6. Borrow a book")
    print("7. Return a book")
    print("8. View all borrowing records")
    print("9. Exit system")
    print("-----------------------------------------------------")

def main():
    init_db()
    seed_data()
    print("Database initialized.")

    while True:
        display_menu()
        choice = input("Please enter your desired action (1-9): ")

        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            try:
                year = int(input("Enter publication year: "))
                copies = int(input("Enter number of copies: "))
                add_book(title, author, year, copies)
                print("Book added successfully!")
            except ValueError:
                print("Invalid input for year or copies. Please enter a number.")
        
        elif choice == '2':
            books = get_all_books()
            if not books:
                print("No books found.")
            else:
                for b in books:
                    print(f"ID: {b['id']} | Title: {b['title']} | Author: {b['author']} | Year: {b['year']} | Copies: {b['copies']}")
                    
        elif choice == '3':
            try:
                book_id = int(input("Enter the ID of the book to remove: "))
                remove_book(book_id)
                print("Book removed if it existed.")
            except ValueError:
                print("Invalid ID.")
                
        elif choice == '4':
            name = input("Enter member's full name: ")
            email = input("Enter member's email address: ")
            if add_member(name, email):
                print("Member registered successfully!")
            else:
                print("Failed to register member (email might already exist).")
                
        elif choice == '5':
            members = get_all_members()
            if not members:
                print("No members found.")
            else:
                for m in members:
                    print(f"ID: {m['id']} | Name: {m['name']} | Email: {m['email']} | Joined: {m['join_date']}")
                    
        elif choice == '6':
            try:
                member_id = int(input("Enter member ID: "))
                book_id = int(input("Enter book ID: "))
                success, message = borrow_book(member_id, book_id)
                print(message)
            except ValueError:
                print("Invalid ID format.")
                
        elif choice == '7':
            try:
                transaction_id = int(input("Enter borrowing transaction ID to return: "))
                success, message = return_book(transaction_id)
                print(message)
            except ValueError:
                print("Invalid transaction ID format.")
                
        elif choice == '8':
            records = get_all_transactions()
            if not records:
                print("No records found.")
            else:
                for r in records:
                    print(f"Trans ID: {r['id']} | Book ID: {r['book_id']} | Member ID: {r['member_id']} | Borrowed: {r['borrow_date']} | Returned: {r['return_date']} | Status: {r['status']}")
                    
        elif choice == '9':
            print("Exiting system. Goodbye!")
            sys.exit(0)
            
        else:
            print("Invalid choice. Please select an option from 1 to 9.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting system unexpectedly.")
        sys.exit(0)
