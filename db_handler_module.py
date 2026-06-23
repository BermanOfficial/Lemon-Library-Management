import sqlite3
import os

DB_FILE = "library.sqlite"
SCHEMA_FILE = "database_schema_setup.sql"

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(SCHEMA_FILE):
        raise FileNotFoundError(f"Schema file {SCHEMA_FILE} is missing.")
        
    with open(SCHEMA_FILE, 'r') as f:
        sql = f.read()
        
    conn = get_connection()
    cursor = conn.cursor()
    cursor.executescript(sql)
    conn.commit()
    conn.close()

def seed_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) as count FROM books")
    count = cursor.fetchone()['count']
    
    if count < 20:
        print("Populating database with sample data...")
        try:
            cursor.execute("DELETE FROM transactions")
            cursor.execute("DELETE FROM books")
            cursor.execute("DELETE FROM members")
        except Exception as e:
            print(f"Notice during reset: {e}")

        books = [
            ("1984", "George Orwell", 1949, 5), ("To Kill a Mockingbird", "Harper Lee", 1960, 4),
            ("The Great Gatsby", "F. Scott Fitzgerald", 1925, 3), ("Pride and Prejudice", "Jane Austen", 1813, 6),
            ("The Catcher in the Rye", "J.D. Salinger", 1951, 2), ("The Lord of the Rings", "J.R.R. Tolkien", 1954, 7),
            ("Harry Potter and the Sorcerer's Stone", "J.K. Rowling", 1997, 10), ("The Hobbit", "J.R.R. Tolkien", 1937, 5),
            ("Fahrenheit 451", "Ray Bradbury", 1953, 4), ("Jane Eyre", "Charlotte Bronte", 1847, 3),
            ("Animal Farm", "George Orwell", 1945, 6), ("Brave New World", "Aldous Huxley", 1932, 4),
            ("The Alchemist", "Paulo Coelho", 1988, 8), ("Crime and Punishment", "Fyodor Dostoevsky", 1866, 3),
            ("The Kite Runner", "Khaled Hosseini", 2003, 5), ("Frankenstein", "Mary Shelley", 1818, 2),
            ("Moby-Dick", "Herman Melville", 1851, 3), ("Wuthering Heights", "Emily Bronte", 1847, 4),
            ("The Picture of Dorian Gray", "Oscar Wilde", 1890, 5), ("The Little Prince", "Antoine de Saint-Exupery", 1943, 7)
        ]
        
        users = [
            ("John Doe", "john@example.com", "2026-01-10"), ("Jane Smith", "jane@example.com", "2026-02-15"),
            ("Alice Johnson", "alice@example.com", "2026-03-20"), ("Bob Brown", "bob@example.com", "2026-04-05"),
            ("Charlie Davis", "charlie@example.com", "2026-05-12"), ("Diana Evans", "diana@example.com", "2026-05-25"),
            ("Frank Green", "frank@example.com", "2026-06-02"), ("Grace Harris", "grace@example.com", "2026-06-14"),
            ("Henry Clark", "henry@example.com", "2026-06-18"), ("Ivy Lewis", "ivy@example.com", "2026-06-20")
        ]

        for title, author, year, copies in books:
            cursor.execute("INSERT INTO books (title, author, year, copies) VALUES (?, ?, ?, ?)", (title, author, year, copies))
            
        for name, email, date in users:
            cursor.execute("INSERT INTO members (name, email, join_date) VALUES (?, ?, ?)", (name, email, date))

        transactions = [
            (1, 1, "2026-06-01", "BORROWED"), (2, 2, "2026-06-05", "BORROWED"),
            (3, 3, "2026-06-10", "RETURNED"), (4, 4, "2026-06-12", "BORROWED")
        ]
        for book_id, member_id, date, status in transactions:
            cursor.execute("INSERT INTO transactions (book_id, member_id, borrow_date, status) VALUES (?, ?, ?, ?)", (book_id, member_id, date, status))
            if status == "BORROWED":
                cursor.execute("UPDATE books SET copies = copies - 1 WHERE id = ?", (book_id,))
            elif status == "RETURNED":
                cursor.execute("UPDATE transactions SET return_date = '2026-06-15' WHERE book_id = ? AND member_id = ?", (book_id, member_id))

        conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    seed_data()
    print("Database ready.")
